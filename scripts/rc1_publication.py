#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""rc.1 publication preflight and idempotent tagging.

States per tag: absent, ok, WRONG:<sha>, ERROR:<reason>. A remote object is
"absent" only when GitHub answers HTTP 404. Any other status (401, 403, 5xx),
a network failure, or an unexpected body is ERROR, whatever the body says.

  preflight: read-only. Exit 0 only if every commit exists, every tag is absent
             or ok, the release state is known and the contributor agreement
             status is success.
  tag:       for one repository: verify or create the local annotated tag, push
             it only if the remote tag is absent, then verify the remote is ok.
             Safe to rerun after an interrupted push. Never moves a tag.
"""
import argparse
import json
import re
import subprocess
import sys

OWNER = 'openAMRobot'
TAG = 'v2.0.0-rc.1'
SHA_RX = re.compile(r'^[0-9a-f]{40}$')
TARGETS = {
    'openamrobot-manifest': '9c8dec5a83adc55c49d5995f3f41f17e859322cb',
    'openamr-platform-sw': '2ac40702deaf3533f9612a1e05d1ea9bb41b996c',
    'openamr-upperbody-sw': '6687f65b8bd03f83ef6c38a7ddaf47eb3bfd18ac',
}
CLA = ('openamr-upperbody-sw', 'dbdbc80662a9814a84d8cc569f5ecf081d4cf09d')


def gh_get(path):
    """Return (status, body) for GET path through gh; status None on a network or tool failure."""
    try:
        p = subprocess.run(['gh', 'api', '-i', path], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return None, ''
    out = p.stdout
    m = re.match(r'HTTP/[\d.]+ (\d{3})', out)
    if not m:
        return None, out + p.stderr
    head, _, body = out.partition('\r\n\r\n') if '\r\n\r\n' in out else out.partition('\n\n')
    return int(m.group(1)), body


def _json(body):
    try:
        return json.loads(body)
    except (ValueError, TypeError):
        return None


def commit_exists(get, repo, sha):
    status, body = get(f'repos/{OWNER}/{repo}/commits/{sha}')
    data = _json(body) if status == 200 else None
    return bool(data) and data.get('sha') == sha


def remote_tag_state(get, repo, expected):
    status, body = get(f'repos/{OWNER}/{repo}/git/ref/tags/{TAG}')
    if status == 404:
        return 'absent'
    if status != 200:
        return f'ERROR:HTTP {status}' if status else 'ERROR:no response'
    ref = _json(body)
    if not isinstance(ref, dict) or ref.get('ref') != f'refs/tags/{TAG}':
        return 'ERROR:unexpected ref body'
    obj = ref.get('object')
    if (not isinstance(obj, dict) or not SHA_RX.fullmatch(str(obj.get('sha', '')))
            or obj.get('type') not in ('tag', 'commit')):
        return 'ERROR:unexpected ref body'
    if obj['type'] == 'commit':
        return f'WRONG:lightweight tag at {obj["sha"]}'
    status, body = get(f'repos/{OWNER}/{repo}/git/tags/{obj["sha"]}')
    if status != 200:
        return f'ERROR:annotated tag HTTP {status}' if status else 'ERROR:no response'
    tag = _json(body)
    target = (tag or {}).get('object') if isinstance(tag, dict) else None
    if (not isinstance(target, dict) or target.get('type') != 'commit'
            or not SHA_RX.fullmatch(str(target.get('sha', '')))):
        return 'ERROR:unexpected tag body'
    return 'ok' if target['sha'] == expected else f'WRONG:{target["sha"]}'


def release_state(get):
    status, body = get(f'repos/{OWNER}/openamrobot-release/releases/tags/{TAG}')
    if status == 404:
        return 'absent'
    if status != 200:
        return f'ERROR:HTTP {status}' if status else 'ERROR:no response'
    rel = _json(body)
    if (not isinstance(rel, dict) or rel.get('tag_name') != TAG
            or not isinstance(rel.get('draft'), bool)):
        return 'ERROR:unexpected release body'
    return 'exists:' + ('draft' if rel.get('draft') else 'published')


def cla_state(get):
    status, body = get(f'repos/{OWNER}/{CLA[0]}/commits/{CLA[1]}/status')
    data = _json(body) if status == 200 else None
    if not isinstance(data, dict):
        return f'ERROR:HTTP {status}' if status else 'ERROR:no response'
    states = [s.get('state') for s in data.get('statuses', []) if s.get('context') == 'license/cla']
    return states[0] if states else 'ERROR:no license/cla status'


def preflight(release_commit, get=gh_get, out=print):
    if not SHA_RX.match(release_commit or ''):
        out('STOP: release commit must be a full 40-character SHA')
        return 1
    targets = {'openamrobot-release': release_commit, **TARGETS}
    ok = True
    for repo, sha in targets.items():
        if not commit_exists(get, repo, sha):
            out(f'{repo} STOP: commit {sha} not confirmed')
            ok = False
            continue
        state = remote_tag_state(get, repo, sha)
        out(f'{repo} {state}')
        ok = ok and state in ('absent', 'ok')
    rel = release_state(get)
    out(f'release {rel}')
    ok = ok and not rel.startswith('ERROR')
    cla = cla_state(get)
    out(f'license/cla {cla}')
    ok = ok and cla == 'success'
    out('PREFLIGHT ' + ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


def git(repo_dir, *args):
    return subprocess.run(['git', '-C', repo_dir, *args], capture_output=True, text=True)


def local_tag_state(repo_dir, expected):
    if git(repo_dir, 'rev-parse', '-q', '--verify', f'refs/tags/{TAG}').returncode != 0:
        return 'absent'
    kind = git(repo_dir, 'cat-file', '-t', f'refs/tags/{TAG}').stdout.strip()
    peeled = git(repo_dir, 'rev-parse', f'refs/tags/{TAG}^{{commit}}').stdout.strip()
    if kind != 'tag':
        return f'WRONG:lightweight tag at {peeled}'
    return 'ok' if peeled == expected else f'WRONG:{peeled}'


def ensure_tag(repo, repo_dir, expected, get=gh_get, push=None, out=print):
    """Create or verify the local annotated tag, push only if the remote is absent, then verify."""
    push = push or (lambda d: git(d, 'push', 'origin', f'refs/tags/{TAG}').returncode == 0)
    local = local_tag_state(repo_dir, expected)
    if local == 'absent':
        if git(repo_dir, 'cat-file', '-e', f'{expected}^{{commit}}').returncode != 0:
            out(f'{repo} STOP: commit {expected} not in the local clone')
            return 1
        r = git(repo_dir, 'tag', '-a', TAG, expected, '-m', 'OpenAMRobot 2.0 Digital Twin rc.1')
        if r.returncode != 0:
            out(f'{repo} STOP: local tag not created: {r.stderr.strip()}')
            return 1
        local = local_tag_state(repo_dir, expected)
    if local != 'ok':
        out(f'{repo} STOP: local tag {local}; it is not moved')
        return 1
    remote = remote_tag_state(get, repo, expected)
    if remote == 'absent':
        if not push(repo_dir):
            out(f'{repo} STOP: push failed; rerun this command')
            return 1
        remote = remote_tag_state(get, repo, expected)
    out(f'{repo} remote {remote}')
    return 0 if remote == 'ok' else 1


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('preflight')
    a.add_argument('--release-commit', required=True)
    b = sub.add_parser('tag')
    b.add_argument('--repo', required=True)
    b.add_argument('--dir', required=True, help='local clone of the repository')
    b.add_argument('--commit', required=True)
    args = p.parse_args(argv)
    if args.cmd == 'preflight':
        return preflight(args.release_commit)
    expected = TARGETS.get(args.repo, args.commit)
    if expected != args.commit or not SHA_RX.match(args.commit):
        print(f'STOP: {args.repo} must be tagged at {expected}')
        return 1
    return ensure_tag(args.repo, args.dir, args.commit)


if __name__ == '__main__':
    sys.exit(main())
