# Release builder state

OA-05 adds a candidate v2.0.0-rc.1 source bundle from exact Git SHAs and a
reviewed SHA-256 source lock. The 2026-10-19 snapshot is for reproducibility
validation; it is not the final release selection or acceptance evidence.

The v0.0.1 archive-input path remains available. The rc.1 path uses the same
build and validation entry points and preserves workspace checkout paths.
Source archive checksums use canonical, uncompressed ZIPs produced from verified
Git commits. Output ZIP metadata and ordering are deterministic.

Integrated main at `c39eda7` on 2026-10-24 after PR #9 merged navigation
installation validation and PR #8 merged the release model. The existing
navigation gate, test configuration, source provenance and compact evidence
remain intact. The archive-input builder still rejects navigation evidence,
archive, pin, package-version and contract mismatches.

The original candidate source pins are unchanged by the rebase. Repinning to
the accepted interfaces contract/package version and final rc.1 component
selection remain separate release work. The release-local snapshot still
requires owner alignment with the workspace release manifest.

Fresh Linux CI exposed host-dependent Git archive line endings in the old
Windows-generated source lock. Export now fixes autocrlf/eol settings; the
source lock is regenerated from the same SHAs. A regression test checks that
opposite host autocrlf defaults produce the same source hash. Checksum
enforcement remains strict; the earlier cached-bundle hash is historical.

No safety implementation is changed. Source bundling does not validate package
builds, firmware, robot operation, physical safety or release readiness.
Upstream build-time downloads are not locked by this source bundle.

Prepared 2026-10-28: pinned-release CI now compares the complete repository
mapping with openamrobot-manifest main's releases/v2.0.0-rc.1.repos. Only
governance/.github is exempt; missing files, missing entries and changed URLs
or SHAs fail. The 19 October source pins and checksums are unchanged.
Manifest PR #17 merged at 80161e5 and #18 merged at d9ab9db. The
workspace main now includes all 13 matching entries, including both drivers.
The historical #17-only snapshot correctly failed for both missing drivers.
On 2026-10-30 the old workflow rerun required unavailable repository admin
rights. This state update triggers fresh PR checks with the source pins,
source checksums and builder code unchanged; hosted results remain pending.

2026-11-20: the manifest moves to the reviewed main of each repository read on
2026-11-20 (release-metadata/v2.0.0-rc.1/RELEASE_NOTES.md lists them) and adds
openamrobot-embodied-ai. The lock is regenerated with lock_release_sources.py
from those SHAs; unchanged entries (upperbody-fw, sllidar_ros2,
micro_ros_agent) keep their previous source hashes. Two local fetch builds gave
identical bundles. The parity check passes only after openamrobot-manifest main
carries the same SHAs (patch in release-metadata/v2.0.0-rc.1/).

2026-11-20 evening: pins unchanged (every pinned main and the micro-ROS-Agent
jazzy branch read at 18:55 UTC equal the manifest), lock unchanged; one local
fetch build again gave sha256 657ed9b3...6530c, 400568111 bytes. The manifest
patch still applies to openamrobot-manifest main 5b782ac and its 42 tests pass.
RUNBOOK.md was dry-run and corrected: merge commits are disabled in this
repository (step 1a), #12 and #18 each need a code-owner approval other than
their author's, the patch is fetched at a fixed commit, the manifest PR body is
prepared (openamrobot-manifest-pr-body.md), the checksum and pin checks are
single commands for PowerShell and bash, and step 8 is the publication-day
status refresh. The integration snapshot records the current heads (upperbody-sw
196dd3f), still not release content. README labels the v0.0.1 Raspberry Pi as
legacy (COMPUTE). release-metadata/RELEASE_NOTES.md (v0.0.1 notes, unchanged)
still names the Raspberry Pi 5 without a legacy label; it is historical metadata
of the v0.0.1 builder and is left for the owner.

2026-11-25: documentation-only preparation supersedes the stale Monday runbook.
Builder #12 is merged; final platform/upperbody main pins, publication audit
closure and fresh hosted evidence remain pending. No pins or lock changed.
No tag or release, including draft publication, without Alex authorization.

Prepared 2026-11-25 (Proposed, draft): the pinned builder accepts an optional
`exclude` mapping in the release config (component to exact file paths). The
listed files are left out of the bundle and named under `excluded` in
MANIFEST.json; the source checksum still covers the whole pinned commit. A
listed path that is not in the source fails the build. Without the key the
bundle is unchanged. `lock_release_sources.py --exclude-file` copies the
mapping into a new lock. Reason: owner decision of 25 Nov on #18 to leave the
manufacturer files under openamr-platform-hw `datasheets/` out of the rc.1
archive. No pin, lock or release config is changed by this entry.

## v2.0.0-rc.1 candidate, 26 Nov 2026

`manifests/v2.0.0-rc.1.repos` equals openamrobot-manifest #23: platform software `2ac4070` and upper body software
`6687f65` (candidate 2; provisional until both are on their release branches) on their `release/2.0.0-rc.1` branches, platform hardware `3394123`, UI `2cf9179`. The lock
`release-config.rc1.json` was regenerated with the 32-path exclusion (`release-metadata/v2.0.0-rc.1/exclude.json`).
Local rehearsal: two fetch builds byte identical, SHA-256 `e1b6226c…85c6` (27 Nov, candidate 2 pins with hardware `bf9fefa`), 3,042 files verified, 0 of 32 excluded
files present. The hosted `Pinned rc.1 release` check stays red on manifest parity until #23 is on manifest `main`.
Release notes rewritten for the Digital Twin scope with every attempt listed; the strict mission target (3 of 3
verdicts on the candidate) was not met: 2 of 3, one leg failed the odometry check by 0.16 mm. Not published, not
tagged. Publication commands are in `release-metadata/v2.0.0-rc.1/RUNBOOK.md`, section 7.

Hardware pin, 27 Nov 2026: `manifests/v2.0.0-rc.1.repos` pins openamr-platform-hw `bf9fefa0250e4e59d4de4e634461d30689944357` (squash merge of openamr-platform-hw#49: public extracts of BOM Issue 7.15 and B-02 rev18.11). The regenerated lock differs from the previous one only in `manifest_sha256` and the hardware source hash; 32 exclusions kept. Two fetch builds from empty directories are byte identical: SHA-256 `e1b6226c29ecddcf3ecc89833cd8f2fa2ad2fd1708e29c1ac5e24e98a13d85c6`, 312,147,032 bytes, 3,042 files verified; the three snapshot files are in the archive and contain no personal names. The earlier `b13a77f1…` describes the archive without the hardware extracts and is no longer an acceptance value. The hosted build is still to run.

Documentation pin, 28 Nov 2026: #18 merged as `066aaf4` (archive `e1b6226c...85c6`). Owner decision the same day: a confidential term must not be in any public source; the docs snapshot `852c32c` contained it in two scripts. openamrobot-docs #103 removed it (merged as `19d5d27`); openamrobot-manifest #27 pins docs `19d5d27`. This branch copies that manifest and regenerates the lock: only `manifest_sha256` and the docs source hash change; 32 exclusions kept. Two local builds, one with a verified fetch, are byte identical: SHA-256 `27ac1ff3ccee2711a8f6ea3233cd8d2f807229fcd343c717229c77c257ec7a7a`, 312,303,741 bytes, 3,058 files verified, 3,059 entries; the term occurs in no file. `e1b6226c` is no longer an acceptance value. Not published, not tagged.

Legacy CAD exclusion, 28 Nov 2026: #21 merged as `2ad1614` (archive `27ac1ff3...7a7a`, post-merge run 46169466837). Independent review found that `mechanical/cad/SW17_3D_model/MMP.00.00.00.000_Multipurpose_mobile_platform.zip` in openamr-platform-hw has 74 unreadable members of 88. Owner decision: exclude that one file through `exclude.json`, keep it in the hardware repository, distribute updated mechanical CAD separately. The lock changes only in its `exclude` list (33 paths); no source hash or pin changes. Two local builds, one with a verified fetch, are byte identical: SHA-256 `a434ca37b0b0e17c9717cb29ddb06a853a0c5d491788f5bb8608d63c30a3750d`, 302,515,293 bytes, 3,057 files verified, 3,058 entries. Against `27ac1ff3` the only payload change is the removed CAD archive; `MANIFEST.json` gains it under `excluded` and `checksums.sha256` loses its line. No nested archive has unreadable members; the confidential term occurs in no file, nested archives included. Not published, not tagged.

## README contributor box (7 December 2026)

Adds a short "Join the team" box near the top of README.md (QA, DevOps and releases track, good first issues, links to botshare.ai/contribute and the contributing guide). Documentation only; no code, dependency or CI change.

## CI hardening follow-up (2026-10-31)

Remaining third-party action tags in the candidate and legacy build workflows are replaced by verified commit SHAs. Build/test command output is retained by an always-run diagnostics upload. Bash pipefail preserves command failures through tee. Successful candidate artifacts remain success-only. No source pins or checksums change.

2026-11-25: CI hardening rebased onto main 438acdf after builder #12 merged.
Checkout pins are consistent at v4.4.0; action comments record exact versions.
Explicit Bash/pipefail rationale documented; always-run diagnostics and
success-only candidate uploads retained. Source pins and lock unchanged.

## RC.2 qualification preparation (3 December 2026)

The draft runbook and gate checklist are in [docs/rc2-qualification](docs/rc2-qualification/README.md). Existing UI runs are rehearsal evidence on the listed revisions. Candidate pins, independent install, archive acceptance and publication remain pending.

4 December: the RC.2 handoff records the proposed 11 December code-freeze dispositions, candidate evidence locations, documentation and media review findings, and the independent install, archive and final QA receipt requirements. Candidate gate results remain pending.

5 December: updated the U05a freeze blocker after the follow-up review and added fillable install, archive and final-QA receipt templates. The 4 December handoff passed repository quality and the pinned rc.1 workflow.

8 December: linked the working RC.2 manifest, current merge-or-defer recommendations and the new Gazebo and SIL findings in the freeze handoff. Candidate results remain pending.

8 December: mapped release criteria R1 to R8 to the gate evidence, recorded Nimish as the sole independent installer and Vignesh as archive acceptance owner, and left all candidate results pending.

9 December: recorded the working manifest validation and refreshed the Upper Body and independent-install evidence status. Candidate qualification remains pending.

9 December: recorded the release and QA dispositions for working pins, the Upper Body fallback, cleanup and evidence counting.

9 December: documented the R7 evidence levels and R8 counting rules for the qualification ledger. Candidate results remain pending.

9 December maintenance: confirmed UI #85 merged as `7347c2164ab04e379c7a38470f79d6fe80407d37` and is included in the working manifest UI pin `736c6c5bb446aafcb24045bd6e65a265dacb1437`; closed superseded manifest #22 without changing pins; linked the existing whole-archive inspection record from the published RC.1 release notes; and requested outstanding independent code-owner dispositions. All 13 RC.2 candidate gates remain Pending. No candidate evidence or acceptance is claimed by this maintenance.

17 December: recorded the frozen R1 inputs, rehearsal receipts and known Platform SW #253 limitation in the qualification ledger. R1 results remain pending.

24 December: added the RC.2 release-note draft for the dated Gazebo snapshot, strict-mode behavior and hosted Digital Twin install evidence. Publication and archive acceptance are pending.

24 December: added the four remaining Operator UI limitations to the RC.2 release-note draft.

24 December: corrected the navigation units and UI pin disposition in the RC.2 draft. Recorded the third-machine SHA-256 match with both hosted archives. Independent archive acceptance remains pending.

25 December: updated all 13 RC.2 gate dispositions and added the publication sheet with the verified hosted candidate digest and outstanding owner receipts.
