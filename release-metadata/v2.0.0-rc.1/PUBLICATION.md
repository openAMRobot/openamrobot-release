# v2.0.0-rc.1 publication sheet

Revised 28 November 2026. This is the one canonical publication procedure; RUNBOOK.md points here. Nothing in this file has been executed. No tag and no release exists. Every step after the preflight waits for the owner's explicit GO.

## Expected values

| Item | Value |
|---|---|
| Archive | `OpenAMRobot-v2.0.0-rc.1-source.zip` |
| SHA-256 | `a434ca37b0b0e17c9717cb29ddb06a853a0c5d491788f5bb8608d63c30a3750d` |
| Size | 302515293 bytes |
| Files | 3057 checksummed files, 3058 ZIP entries, 14 repositories, 33 excluded files |
| Manifest | openamrobot-manifest `9c8dec5a83adc55c49d5995f3f41f17e859322cb` |
| Platform software | `2ac40702deaf3533f9612a1e05d1ea9bb41b996c` |
| Upper body software | `6687f65b8bd03f83ef6c38a7ddaf47eb3bfd18ac` |
| Release commit | the commit of openamrobot-release `main` named in the owner's GO comment; its `Pinned rc.1 release` run must show the SHA-256 above |

Superseded archive values, not acceptance values: `e1b6226c...85c6` (docs `852c32c`), `27ac1ff3...7a7a` (included the damaged legacy CAD archive, see the release notes).

## Preconditions (all must be true)

| # | Condition |
|---|---|
| 1 | Platform and upper body `release/2.0.0-rc.1` branches are at the commits above |
| 2 | Contributor agreement of upperbody-sw #141 is signed (`license/cla` success) |
| 3 | openamrobot-manifest `main` is at the manifest commit above or contains it |
| 4 | The release commit is on openamrobot-release `main`, reached through approved pull requests |
| 5 | `Pinned rc.1 release` on the release commit is green and prints the SHA-256 above for both builds |
| 6 | The release owner has downloaded that artifact and verified SHA-256, size and file count |
| 7 | openamrobot-docs #102 is approved on its final head by a documentation code owner |
| 8 | Independent acceptance reports no blocking finding |
| 9 | The owner's GO comment on the release pull request names the release commit |

## Tags

Four repositories get the annotated tag `v2.0.0-rc.1`: openamrobot-release at the release commit, openamrobot-manifest at `9c8dec5`, openamr-platform-sw at `2ac4070`, openamr-upperbody-sw at `6687f65`. The other repositories are not tagged; their commits are in `MANIFEST.json` and `manifests/v2.0.0-rc.1.repos`. The documentation is versioned by its path (`.../digital-twin/rc1/`).

## Preflight (read-only; run before and after GO)

```sh
python3 scripts/rc1_publication.py preflight --release-commit <full SHA from the owner's GO comment>
```

It prints one line per repository and ends with `PREFLIGHT PASS` (exit 0) or `PREFLIGHT FAIL` (exit 1). States: `absent` only when GitHub answers HTTP 404; `ok` when the annotated tag exists and peels to the expected commit; `WRONG:<sha>` for another commit or a lightweight tag; `ERROR:<reason>` for 401, 403, 5xx, network failures or an unexpected body, whatever the body text says. The release line is `absent`, `exists:draft`, `exists:published` or `ERROR`. Anything other than `absent` or `ok` for a tag, an `ERROR` for the release, or a contributor agreement state other than `success` fails the preflight. Offline tests: `tests/test_rc1_publication.py`.

## Sequence after GO

1. Run the preflight with the release commit from the GO comment. Continue only if every line is `absent` or `ok` and the contributor agreement line is `success`.
2. Put the archive and its `.sha256` sidecar in `./candidate/`: the release owner's verified download of the hosted artifact, or a rebuild from a clean checkout of the release commit (`python3 scripts/build_pinned_release.py --config release-config.rc1.json --output-dir candidate --cache-dir cache --fetch`; the builder writes both files). Then `(cd candidate && sha256sum -c OpenAMRobot-v2.0.0-rc.1-source.zip.sha256)` and compare with the SHA-256 and size above. Any other value: stop.
3. Tag each repository from a local clone that contains the commit, release repository included:
   ```sh
   python3 scripts/rc1_publication.py tag --repo openamr-platform-sw   --dir <clone> --commit 2ac40702deaf3533f9612a1e05d1ea9bb41b996c
   python3 scripts/rc1_publication.py tag --repo openamr-upperbody-sw  --dir <clone> --commit 6687f65b8bd03f83ef6c38a7ddaf47eb3bfd18ac
   python3 scripts/rc1_publication.py tag --repo openamrobot-manifest  --dir <clone> --commit 9c8dec5a83adc55c49d5995f3f41f17e859322cb
   python3 scripts/rc1_publication.py tag --repo openamrobot-release   --dir <clone> --commit <release commit>
   ```
   Each call keeps a correct existing local annotated tag or creates it, stops on a wrong local tag, pushes only when the remote tag is `absent`, and ends with `remote ok`. After an interrupted push, run the same call again. Then run the preflight again: all four tags must be `ok`.
4. Create the draft pre-release from a checkout of the release commit:
   ```sh
   gh release create v2.0.0-rc.1 --repo openAMRobot/openamrobot-release --verify-tag --prerelease --draft \
     --title "OpenAMRobot 2.0 Digital Twin rc.1" \
     --notes-file release-metadata/v2.0.0-rc.1/RELEASE_NOTES.md \
     candidate/OpenAMRobot-v2.0.0-rc.1-source.zip candidate/OpenAMRobot-v2.0.0-rc.1-source.zip.sha256 \
     manifests/v2.0.0-rc.1.repos release-config.rc1.json
   ```
5. Download the four assets from the draft into an empty directory and verify the checksum and size again.
6. Publish: `gh release edit v2.0.0-rc.1 --repo openAMRobot/openamrobot-release --draft=false`. It stays a pre-release.
7. Documentation: one commit on openamrobot-docs #102 replaces `git -C openamrobot-manifest checkout 9c8dec5...` by `git -C openamrobot-manifest checkout v2.0.0-rc.1` in `installation.md` and `quick-start.md` and removes the pre-publication notes. Strict build; a documentation code owner approves and merges #102; the site deploys from `main`. The release notes in this repository need no change.

## Recovery from a partial failure

Recovery always starts with the preflight; its states decide the next step.

- `absent` after a failed push: rerun the `tag` call of step 3 for that repository; it reuses a correct local tag.
- `ok`: nothing to do; existing correct tags are kept.
- `WRONG:<sha>`: stop and report; the owner decides. Never move or delete a tag without that decision.
- `ERROR`: not a tag state; fix access or network and rerun the preflight.
- Draft release with a wrong asset: delete that asset from the draft only, upload the verified file, verify again. Never change assets of a published release.
- A published release is wrong: do not delete it; correct its text and decide on a follow-up release with the owner.
- Docs deployment failed: the release stays valid; the release notes contain the install commands.

## What a user downloads

The release asset `OpenAMRobot-v2.0.0-rc.1-source.zip` is the coordinated source snapshot of all 14 repositories at their pinned commits (3,057 files, 302,515,293 bytes). GitHub also shows "Source code (zip)" and "Source code (tar.gz)" on every release: those two are only this builder repository.

## After publication

- From a machine that was not involved: download the asset and the checksum file from the public release page and run `sha256sum -c`.
- Follow Start here and the quick start from a clean Ubuntu 24.04 machine using the tag.
- Check that https://docs.openamrobot.ai/ shows the rc.1 section and that the links to the release resolve.
- Record the release URL, the asset hash and the time in the evidence register.

## Public description (first paragraph of the release text)

OpenAMRobot 2.0 rc.1 is the first release candidate of the Digital Twin of OpenAMRobot 2.0, an open-source Embodied AI robot platform: a mobile base, a lift and two arms in Gazebo Harmonic with ROS 2 Jazzy, Nav2, MoveIt 2 and device emulators on virtual CAN. It is simulation software for developers; the whole-robot mission is sequential (drive, lift, reach, grasp, retreat). It is not hardware, physical acceptance or safety evidence. **Download `OpenAMRobot-v2.0.0-rc.1-source.zip`** for the complete source record (the legacy SolidWorks CAD archive of the mobile platform is omitted; updated mechanical CAD is distributed separately); the automatic "Source code" files below contain only the release tooling. To run it, follow Start here and the quick start in the documentation. The operator UI is not supported in rc.1: its rosbridge has no authentication, so use it only in an isolated simulation.

## Acknowledgements (proposal, the documentation owner decides the list)

Reviews and decisions for this candidate, by GitHub account: skunal3318 (navigation), Evans-Kwashie (SIL and base controller), panthera-momagdii (upper body), KARTHIKEYAN124 (manifest and release), wikki26 (desktop verification), anandgawai123456-glitch (documentation). Arm description, drivers and CAN library: the upstream OpenArm project (Apache-2.0). Further contributors are named in the AUTHORS and commit history of each repository.
