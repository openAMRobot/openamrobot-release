"""Offline tests for the rc.1 publication preflight and idempotent tagging."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import rc1_publication as pub

REL = 'a' * 40
TAG_OBJ = 'b' * 40


def ref_body(sha, kind='tag'):
    return json.dumps({'ref': f'refs/tags/{pub.TAG}', 'object': {'sha': sha, 'type': kind}})


def tag_body(commit):
    return json.dumps({'sha': TAG_OBJ, 'object': {'sha': commit, 'type': 'commit'}})


class FakeGitHub:
    """Answers GET paths; defaults: commits exist, tags and release 404, CLA success."""

    def __init__(self, overrides=None):
        self.over = overrides or {}

    def __call__(self, path):
        for key, value in self.over.items():
            if key in path:
                return value
        if '/commits/' in path and path.endswith('/status'):
            return 200, json.dumps({'statuses': [{'context': 'license/cla', 'state': 'success'}]})
        if '/commits/' in path:
            return 200, json.dumps({'sha': path.rsplit('/', 1)[1]})
        return 404, json.dumps({'message': 'Not Found'})


def run_preflight(gh):
    lines = []
    code = pub.preflight(REL, get=gh, out=lines.append)
    return code, lines


class RemoteStateTests(unittest.TestCase):
    def state(self, status, body=''):
        return pub.remote_tag_state(lambda p: (status, body), 'openamr-platform-sw', TARGETS_PLATFORM)

    def test_genuine_404_is_absent(self):
        self.assertEqual(self.state(404, '{"message":"Not Found"}'), 'absent')

    def test_403_is_error(self):
        self.assertTrue(self.state(403, '{"message":"Resource not accessible"}').startswith('ERROR'))

    def test_502_with_not_found_body_is_error(self):
        self.assertTrue(self.state(502, '{"message":"Not Found"}').startswith('ERROR'))

    def test_network_error_is_error(self):
        self.assertTrue(self.state(None, 'Not Found').startswith('ERROR'))

    def test_malformed_body_is_error(self):
        self.assertTrue(self.state(200, 'not json').startswith('ERROR'))

    def test_unexpected_ref_name_fails_preflight(self):
        for ref in (None, 'refs/tags/some-other-tag'):
            with self.subTest(ref=ref):
                body = json.loads(ref_body(TAG_OBJ))
                if ref is None:
                    del body['ref']
                else:
                    body['ref'] = ref
                gh = FakeGitHub({
                    'git/ref/tags': (200, json.dumps(body)),
                    'git/tags/': (200, tag_body(TARGETS_PLATFORM)),
                })
                code, lines = run_preflight(gh)
                self.assertEqual(code, 1)
                self.assertIn('openamr-platform-sw ERROR:unexpected ref body', lines)
                self.assertIn('PREFLIGHT FAIL', lines)

    def test_correct_remote_annotated_tag_is_ok(self):
        gh = FakeGitHub({'git/ref/tags': (200, ref_body(TAG_OBJ)), 'git/tags/': (200, tag_body(TARGETS_PLATFORM))})
        self.assertEqual(pub.remote_tag_state(gh, 'openamr-platform-sw', TARGETS_PLATFORM), 'ok')

    def test_wrong_remote_annotated_tag_is_wrong(self):
        gh = FakeGitHub({'git/ref/tags': (200, ref_body(TAG_OBJ)), 'git/tags/': (200, tag_body('c' * 40))})
        self.assertEqual(pub.remote_tag_state(gh, 'openamr-platform-sw', TARGETS_PLATFORM), 'WRONG:' + 'c' * 40)

    def test_remote_lightweight_tag_is_wrong(self):
        gh = FakeGitHub({'git/ref/tags': (200, ref_body(TARGETS_PLATFORM, 'commit'))})
        self.assertTrue(pub.remote_tag_state(gh, 'openamr-platform-sw', TARGETS_PLATFORM).startswith('WRONG'))

    def test_annotated_tag_object_unreadable_is_error(self):
        gh = FakeGitHub({'git/ref/tags': (200, ref_body(TAG_OBJ)), 'git/tags/': (503, '')})
        self.assertTrue(pub.remote_tag_state(gh, 'openamr-platform-sw', TARGETS_PLATFORM).startswith('ERROR'))


TARGETS_PLATFORM = pub.TARGETS['openamr-platform-sw']


class PreflightTests(unittest.TestCase):
    def test_all_absent_passes(self):
        code, lines = run_preflight(FakeGitHub())
        self.assertEqual(code, 0, lines)
        self.assertIn('release absent', lines)

    def test_tag_lookup_502_not_found_fails_closed(self):
        code, lines = run_preflight(FakeGitHub({'git/ref/tags': (502, '{"message":"Not Found"}')}))
        self.assertEqual(code, 1)
        self.assertTrue(any('ERROR' in l for l in lines))

    def test_release_lookup_403_fails_closed(self):
        code, lines = run_preflight(FakeGitHub({'releases/tags': (403, '{"message":"Forbidden"}')}))
        self.assertEqual(code, 1)
        self.assertIn('release ERROR:HTTP 403', lines)

    def test_release_genuine_404_is_absent_and_existing_release_reported(self):
        self.assertEqual(pub.release_state(lambda p: (404, '{}')), 'absent')
        body = json.dumps({'tag_name': pub.TAG, 'draft': True})
        self.assertEqual(pub.release_state(lambda p: (200, body)), 'exists:draft')
        body = json.dumps({'tag_name': pub.TAG, 'draft': False})
        self.assertEqual(pub.release_state(lambda p: (200, body)), 'exists:published')

    def test_missing_or_non_boolean_draft_fails_preflight(self):
        for extra_fields in ({}, {'draft': 'false'}, {'draft': 0}, {'draft': None}):
            with self.subTest(extra_fields=extra_fields):
                body = json.dumps({'tag_name': pub.TAG, **extra_fields})
                code, lines = run_preflight(FakeGitHub({'releases/tags': (200, body)}))
                self.assertEqual(code, 1)
                self.assertIn('release ERROR:unexpected release body', lines)
                self.assertIn('PREFLIGHT FAIL', lines)

    def test_network_error_on_commit_fails_closed(self):
        code, lines = run_preflight(FakeGitHub({f'commits/{REL}': (None, '')}))
        self.assertEqual(code, 1)

    def test_pending_cla_fails(self):
        status = json.dumps({'statuses': [{'context': 'license/cla', 'state': 'pending'}]})
        code, _ = run_preflight(FakeGitHub({'/status': (200, status)}))
        self.assertEqual(code, 1)

    def test_short_release_commit_rejected(self):
        self.assertEqual(pub.preflight('2ad1614', get=FakeGitHub(), out=lambda s: None), 1)


class LocalTagTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        d = self.dir = self.tmp.name
        env = ['-c', 'user.name=t', '-c', 'user.email=t@example.invalid']
        subprocess.run(['git', 'init', '-q', d], check=True)
        # A runner may have no global git identity; annotated tags need one.
        subprocess.run(['git', '-C', d, 'config', 'user.name', 't'], check=True)
        subprocess.run(['git', '-C', d, 'config', 'user.email', 't@example.invalid'], check=True)
        subprocess.run(['git', '-C', d, *env, 'commit', '-q', '--allow-empty', '-m', 'one'], check=True)
        self.c1 = subprocess.run(['git', '-C', d, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
        subprocess.run(['git', '-C', d, *env, 'commit', '-q', '--allow-empty', '-m', 'two'], check=True)
        self.c2 = subprocess.run(['git', '-C', d, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
        self.env = env

    def annotate(self, commit):
        subprocess.run(['git', '-C', self.dir, *self.env, 'tag', '-a', pub.TAG, commit, '-m', 'x'], check=True)

    def test_local_absent_correct_and_wrong(self):
        self.assertEqual(pub.local_tag_state(self.dir, self.c1), 'absent')
        self.annotate(self.c1)
        self.assertEqual(pub.local_tag_state(self.dir, self.c1), 'ok')
        self.assertEqual(pub.local_tag_state(self.dir, self.c2), 'WRONG:' + self.c1)

    def test_wrong_local_tag_stops_and_is_not_moved(self):
        self.annotate(self.c2)
        pushed = []
        code = pub.ensure_tag('r', self.dir, self.c1, get=FakeGitHub(), push=lambda d: pushed.append(d) or True,
                              out=lambda s: None)
        self.assertEqual(code, 1)
        self.assertEqual(pushed, [])
        self.assertEqual(pub.local_tag_state(self.dir, self.c2), 'ok')

    def test_partial_push_then_safe_rerun(self):
        remote = {'state': 404}

        def gh(path):
            if 'git/ref/tags' in path:
                return (404, '{}') if remote['state'] == 404 else (200, ref_body(TAG_OBJ))
            if 'git/tags/' in path:
                return 200, tag_body(self.c1)
            return FakeGitHub()(path)

        # First run: tag created locally, push fails (interrupted).
        code = pub.ensure_tag('r', self.dir, self.c1, get=gh, push=lambda d: False, out=lambda s: None)
        self.assertEqual(code, 1)
        self.assertEqual(pub.local_tag_state(self.dir, self.c1), 'ok')

        # Rerun: the existing correct local tag is reused, push succeeds, remote verified ok.
        def push(d):
            remote['state'] = 200
            return True
        lines = []
        code = pub.ensure_tag('r', self.dir, self.c1, get=gh, push=push, out=lines.append)
        self.assertEqual(code, 0, lines)
        self.assertIn('r remote ok', lines)

        # Third run: nothing to do, no push.
        pushed = []
        code = pub.ensure_tag('r', self.dir, self.c1, get=gh, push=lambda d: pushed.append(d) or True, out=lambda s: None)
        self.assertEqual((code, pushed), (0, []))

    def test_remote_error_never_pushes(self):
        pushed = []
        gh = FakeGitHub({'git/ref/tags': (502, '{"message":"Not Found"}')})
        code = pub.ensure_tag('r', self.dir, self.c1, get=gh, push=lambda d: pushed.append(d) or True, out=lambda s: None)
        self.assertEqual((code, pushed), (1, []))

    def test_correct_remote_tag_is_kept(self):
        gh = FakeGitHub({'git/ref/tags': (200, ref_body(TAG_OBJ)), 'git/tags/': (200, tag_body(self.c1))})
        pushed = []
        code = pub.ensure_tag('r', self.dir, self.c1, get=gh, push=lambda d: pushed.append(d) or True, out=lambda s: None)
        self.assertEqual((code, pushed), (0, []))


if __name__ == '__main__':
    unittest.main()
