# v2.0.0-rc.1 publication sheet

Prepared 26 November 2026, revised 28 November 2026. Nothing in this file has been executed. No tag and no release exists. Every step after "Preconditions" waits for the owner's explicit GO.

## Preconditions (all must be true)

| # | Condition | State on 28 Nov 2026 |
|---|---|---|
| 1 | openamr-platform-sw `release/2.0.0-rc.1` is at `2ac40702deaf3533f9612a1e05d1ea9bb41b996c` | done |
| 2 | openamr-upperbody-sw `release/2.0.0-rc.1` is at `6687f65b8bd03f83ef6c38a7ddaf47eb3bfd18ac` | done (upperbody-sw #146) |
| 3 | Contributor agreement of upperbody-sw #141 is signed | done (`license/cla` success, 28 Nov) |
| 4 | openamrobot-manifest `main` pins candidate 2, hardware `bf9fefa` and docs `19d5d27` | open: manifest #27 (docs pin) |
| 5 | `Pinned rc.1 release` on the final head of openamrobot-release #21 is green and its artifact has SHA-256 `27ac1ff3ccee2711a8f6ea3233cd8d2f807229fcd343c717229c77c257ec7a7a`, 312303741 bytes, 3058 files | open: needs condition 4 |
| 6 | The release owner has downloaded that artifact, verified it and approved #21; #21 is merged | open |
| 7 | openamrobot-docs #102 is approved on its final head by a documentation code owner | open |
| 8 | Independent acceptance (Codex) reports no P0 finding | open |
| 9 | Owner's GO, written on #21 | open |

History: #18 merged as `066aaf4` with the archive `e1b6226c...85c6`. That archive contained docs `852c32c`, replaced on 28 November (owner decision: a confidential term must not be in any public source). `e1b6226c` is not an acceptance value.

## Tags

Four repositories get the annotated tag `v2.0.0-rc.1`.

| Repository | Target commit | Why |
|---|---|---|
| openAMRobot/openamrobot-release | merge commit of #21 | carries the GitHub release, the archive and the checksum |
| openAMRobot/openamrobot-manifest | `9c8dec5a83adc55c49d5995f3f41f17e859322cb` (merge of #27) | installation entry point: users check out this tag and run the bootstrap script |
| openAMRobot/openamr-platform-sw | `2ac40702deaf3533f9612a1e05d1ea9bb41b996c` | qualified source |
| openAMRobot/openamr-upperbody-sw | `6687f65b8bd03f83ef6c38a7ddaf47eb3bfd18ac` | qualified source |

Not tagged: the other repositories of the source inventory. Their exact commits are in `MANIFEST.json` inside the archive and in `manifests/v2.0.0-rc.1.repos`. The documentation is versioned by its path (`.../digital-twin/rc1/`).

## Preflight (run first; any failure stops publication)

```sh
set -eu
check() { # repo commit
  got=$(gh api "repos/openAMRobot/$1/git/ref/tags/v2.0.0-rc.1" --jq .object.sha 2>/dev/null || true)
  if [ -n "$got" ]; then echo "tag exists in $1 at $got: verify, never move it"; exit 1; fi
  gh api "repos/openAMRobot/$1/commits/$2" --jq .sha >/dev/null
}
check openamrobot-release <merge commit of #21>
check openamrobot-manifest 9c8dec5a83adc55c49d5995f3f41f17e859322cb
check openamr-platform-sw 2ac40702deaf3533f9612a1e05d1ea9bb41b996c
check openamr-upperbody-sw 6687f65b8bd03f83ef6c38a7ddaf47eb3bfd18ac
gh api repos/openAMRobot/openamr-upperbody-sw/commits/dbdbc80662a9814a84d8cc569f5ecf081d4cf09d/status --jq '.statuses[]|select(.context=="license/cla").state' | grep -qx success
```

## Sequence after GO

1. Put the verified artifact in `./candidate/`: the release owner's verified download, or a rebuild from the lock (`python3 scripts/build_pinned_release.py --config release-config.rc1.json --output-dir candidate --cache-dir cache --fetch`). Then `(cd candidate && sha256sum -c OpenAMRobot-v2.0.0-rc.1-source.zip.sha256)`, and the hash must be `27ac1ff3...7a7a`. Any other hash: stop.
2. Tag the source repositories and the manifest (annotated, exact commits):
   ```sh
   for x in "openamr-platform-sw 2ac40702deaf3533f9612a1e05d1ea9bb41b996c" \
            "openamr-upperbody-sw 6687f65b8bd03f83ef6c38a7ddaf47eb3bfd18ac" \
            "openamrobot-manifest 9c8dec5a83adc55c49d5995f3f41f17e859322cb"; do
     set -- $x
     git -C "$1" tag -a v2.0.0-rc.1 "$2" -m "OpenAMRobot 2.0 Digital Twin rc.1"
     git -C "$1" push origin v2.0.0-rc.1
   done
   ```
3. Create the release as a draft (RUNBOOK.md section 7): tag `v2.0.0-rc.1` on the merge commit of #21, title "OpenAMRobot 2.0 Digital Twin rc.1", body from `RELEASE_NOTES.md`, assets: the ZIP, its `.sha256`, `manifests/v2.0.0-rc.1.repos` and `release-config.rc1.json`, marked as a pre-release.
4. Check the draft: download the ZIP and the checksum file from the draft and verify again.
5. Publish: `gh release edit v2.0.0-rc.1 --repo openAMRobot/openamrobot-release --draft=false`. It stays a pre-release.
6. Documentation: one commit on openamrobot-docs #102 replaces `git -C openamrobot-manifest checkout 24e903d...` by `git -C openamrobot-manifest checkout v2.0.0-rc.1` in `installation.md` and `quick-start.md` and removes the pre-publication notes. Strict build; a documentation code owner approves and merges #102; the site deploys from `main`. The release notes in this repository need no change: they name the manifest commit and its tag.

## Recovery from a partial failure

- A tag was pushed to a wrong commit: stop, report it, and do not move or delete it without the owner's decision.
- A tag push failed: run the preflight again, then repeat only the missing tag.
- The draft has a wrong asset: delete that asset from the draft only (never from a published release), upload the verified file, verify again.
- A published release is wrong: do not delete it; edit its text to say so and decide on a corrected release with the owner.
- Docs deployment failed: the release stays valid; fix the docs pipeline, the install line in the release notes works without the site.

## What a user downloads

The release asset `OpenAMRobot-v2.0.0-rc.1-source.zip` is the coordinated source snapshot of all 14 repositories at their pinned commits (3,058 files, 312,303,741 bytes). GitHub also shows "Source code (zip)" and "Source code (tar.gz)" on every release: those two are only this builder repository.

## After publication

- From a machine that was not involved: download the asset and the checksum file from the public release page and run `sha256sum -c`.
- Follow Start here and the quick start from a clean Ubuntu 24.04 machine using the tag.
- Check that https://docs.openamrobot.ai/ shows the rc.1 section and that the links to the release resolve.
- Record the release URL, the asset hash and the time in the evidence register.

## Public description (first paragraph of the release text)

OpenAMRobot 2.0 rc.1 is the first release candidate of the Digital Twin of OpenAMRobot 2.0, an open-source Embodied AI robot platform: a mobile base, a lift and two arms in Gazebo Harmonic with ROS 2 Jazzy, Nav2, MoveIt 2 and device emulators on virtual CAN. It is simulation software for developers; the whole-robot mission is sequential (drive, lift, reach, grasp, retreat). It is not hardware, physical acceptance or safety evidence. **Download `OpenAMRobot-v2.0.0-rc.1-source.zip`** for the complete source record; the automatic "Source code" files below contain only the release tooling. To run it, follow Start here and the quick start in the documentation. The operator UI is not supported in rc.1: its rosbridge has no authentication, so use it only in an isolated simulation.

## Acknowledgements (proposal, the documentation owner decides the list)

Reviews and decisions for this candidate, by GitHub account: skunal3318 (navigation), Evans-Kwashie (SIL and base controller), panthera-momagdii (upper body), KARTHIKEYAN124 (manifest and release), wikki26 (desktop verification), anandgawai123456-glitch (documentation). Arm description, drivers and CAN library: the upstream OpenArm project (Apache-2.0). Further contributors are named in the AUTHORS and commit history of each repository.
