# RC.2 qualification and handoff

The 18 December release decision uses evidence from the exact candidate. Keep the candidate ref or digest blank until frozen. Existing evidence in the gate checklist records prior runs. At the 16 December qualification freeze, record any feature without mandatory passing evidence for the release authority's decision.

## 11 December code freeze

Record the frozen manifest and per-repository SHAs, open exceptions and their approvers, and the required CI runs. The following dispositions are proposed for the freeze review.

| Change | Evidence and proposed disposition |
| --- | --- |
| UI apt retries | [UI #85](https://github.com/openAMRobot/openamrobot-ui/pull/85) merged on 6 December as `7347c2164ab04e379c7a38470f79d6fe80407d37`. Confirm that the selected candidate UI pin contains this merge; the working manifest UI pin does. |
| Release diagnostics | [Release #14](https://github.com/openAMRobot/openamrobot-release/pull/14) passed the [pinned release build](https://github.com/openAMRobot/openamrobot-release/actions/runs/47408431602) and [pinned navigation install](https://github.com/openAMRobot/openamrobot-release/actions/runs/47408431464). Include after maintainer merge. These runs cover rc.1 pins. |
| ROS apt-source bootstrap | [Upperbody #119](https://github.com/openAMRobot/openamr-upperbody-sw/pull/119) passed the [a7 simulation rerun](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/47406270312). Earlier a6 and emulator checks passed. Include after maintainer review and merge. The old-baseline [#120](https://github.com/openAMRobot/openamr-upperbody-sw/pull/120) can close once the main-targeted fix lands. |
| CTL-017 SIL flake | Keep [platform-sw #219](https://github.com/openAMRobot/openamr-platform-sw/issues/219) open until the regression owner records the failed attempt, passing rerun and candidate test disposition. |
| Upper Body | [U05a follow-up review](https://github.com/openAMRobot/openamrobot-ui/pull/86#pullrequestreview-6203005203) confirms seeded zeros were removed. A silent feed can still leave the pose marked live, and a partial sample can refresh older values. Resolve those cases and verify them on the route before sign-off. [U05b](https://github.com/openAMRobot/openamrobot-ui/pull/76#pullrequestreview-6195708900) and [U05d](https://github.com/openAMRobot/openamrobot-ui/pull/77#pullrequestreview-6195709202) have reviewed fixtures. Apply the read-only fallback below if contracts are unaccepted. |

### 8 December freeze update

Use [Manifest #30](https://github.com/openAMRobot/openamrobot-manifest/pull/30) as the working pin list for regression. Record the manifest revision with every run. The draft pins and their green manifest checks are preparation for qualification.

- **Include when the UI pin contains them:** the merged conflict-marker guard [UI #78](https://github.com/openAMRobot/openamrobot-ui/pull/78) and APT retry change [UI #85](https://github.com/openAMRobot/openamrobot-ui/pull/85).
- **Review before inclusion:** [Release #14](https://github.com/openAMRobot/openamrobot-release/pull/14) passed its release and navigation install workflows. [Upperbody #119](https://github.com/openAMRobot/openamr-upperbody-sw/pull/119) still needs owner adoption before leaving draft.
- **Defer unaccepted runtime bindings:** the [display-scope decision](https://github.com/openAMRobot/openamrobot-ui/pull/68#issuecomment-7443782991) allows the fixture reviews to proceed. Keep cards read-only and Operate off if the runtime contracts remain unaccepted on 9 December. The opt-in Reporting view still needs its owner's agreement.
- **Carry into qualification:** [Gazebo strict verdict #154](https://github.com/openAMRobot/openamr-upperbody-sw/issues/154), [SIL startup and Renode failures #221](https://github.com/openAMRobot/openamr-platform-sw/issues/221), and [intermittent SIL #219](https://github.com/openAMRobot/openamr-platform-sw/issues/219). Gate owners should record dispositions and exact-candidate reruns.

### 9 December evidence check

- [Manifest #30](https://github.com/openAMRobot/openamrobot-manifest/pull/30) is at working revision `c1c7be487d76118ecd03a91b84c6a5db0be5359b`. [Manifest validation](https://github.com/openAMRobot/openamrobot-manifest/actions/runs/48098227822), [Jazzy source drivers](https://github.com/openAMRobot/openamrobot-manifest/actions/runs/48098227879) and [repository quality](https://github.com/openAMRobot/openamrobot-manifest/actions/runs/48098228821) passed on that revision. Track each regression against its actual manifest SHA.
- [UI #86](https://github.com/openAMRobot/openamrobot-ui/pull/86) passed [CI](https://github.com/openAMRobot/openamrobot-ui/actions/runs/48099888626) at `d349d4a` with the per-joint freshness fix and received the release QA review. Code-owner disposition remains pending.
- Nimish's first clean-machine receipt was not found in the release evidence checked on 9 December. Keep R5 pending. The hosted rc.1 rehearsal is procedural evidence.

### 9 December evidence-maintenance update

- Confirmed that [UI #85](https://github.com/openAMRobot/openamrobot-ui/pull/85) merged as `7347c2164ab04e379c7a38470f79d6fe80407d37` and is an ancestor of the working manifest's UI pin `736c6c5bb446aafcb24045bd6e65a265dacb1437`. The older include-after-merge proposal above is superseded by this record.
- Closed obsolete [Manifest #22](https://github.com/openAMRobot/openamrobot-manifest/pull/22) as superseded by the merged RC.1 pin selection. No release pin was changed by that cleanup.
- Added the existing [whole-archive inspection record](https://github.com/openAMRobot/openamrobot-release/pull/22#pullrequestreview-6099526237) to the published RC.1 release notes. This links prior local evidence; it is not a new RC.2 archive scan.
- Requested the outstanding independent code-owner dispositions for [Release #14](https://github.com/openAMRobot/openamrobot-release/pull/14), [.github #107](https://github.com/openAMRobot/.github/pull/107), [UI #55](https://github.com/openAMRobot/openamrobot-ui/pull/55), [UI #83](https://github.com/openAMRobot/openamrobot-ui/pull/83) and [Docs #113](https://github.com/openAMRobot/openamrobot-docs/pull/113). Their review/merge gates remain external to this runbook change.
- All 13 RC.2 candidate gate rows remain Pending. No candidate ref, digest, regression, independent install, archive acceptance or final release decision is added by this maintenance update.

### 9 December release and QA dispositions

| Item | Disposition for freeze coordination |
| --- | --- |
| Working manifest | Use [Manifest #30](https://github.com/openAMRobot/openamrobot-manifest/pull/30) at `c1c7be487d76118ecd03a91b84c6a5db0be5359b` for current regression planning. All 12 organization pins matched their default branches when checked on 9 December. Record the manifest SHA actually tested. After code freeze, accept a targeted pin change only with its reason and affected gate reruns. |
| Upper Body runtime scope | Use the [accepted display defaults](https://github.com/openAMRobot/openamrobot-ui/pull/68#issuecomment-7443782991). Apply the plan's read-only fallback for release planning. Show unavailable telemetry as UNKNOWN and leave Operate off. Production bindings stay deferred pending accepted ArmStatus and [manipulation API](https://github.com/openAMRobot/openamrobot-interfaces/pull/36) contracts and candidate evidence. Code-owner review of the page remains a separate step. |
| ROS setup fix | Keep [Upperbody #119](https://github.com/openAMRobot/openamr-upperbody-sw/pull/119) in the pre-freeze queue pending owner adoption. Close [#120](https://github.com/openAMRobot/openamr-upperbody-sw/pull/120) after #119 merges. |
| Cleanup | Keep proposed closure dispositions open until the repository owner signs off and each entry links its replacement or tracking issue. Keep the seven individual decisions from open item 58 with their designated decision makers. For Platform FW #76–#82, [#85](https://github.com/openAMRobot/openamr-platform-fw/pull/85) contains the original heads in its history. Evans reviews retained scope before closure. |
| Evidence accounting | Retain failed attempts alongside passing reruns. Keep the [Gazebo strict verdict](https://github.com/openAMRobot/openamr-upperbody-sw/issues/154) and [SIL startup and Renode failures](https://github.com/openAMRobot/openamr-platform-sw/issues/221) outside the passing gate count until reviewed candidate evidence is available. The install gate stays pending until Nimish's receipt is attached. |

## Release criteria R1–R8

Use the [13-gate checklist](gates.csv) for receipt locations. The crosswalk also identifies evidence that belongs in the release notes or applies across test gates. All candidate criteria are pending.

| Criterion | Owner | Gate rows and evidence to attach |
| --- | --- | --- |
| R1 — Gazebo regression | Twin integration lead | Gazebo. Attach three full regression receipts and the ledger of ten successful starts. If Alex approves an exception, record its scope, owner and date. |
| R2 — Firmware Option A | Electrical owner | Firmware host tests and Firmware SIL. Link the exact Option A build and drive SIL evidence. Record the evidence level agreed with the owner. |
| R3 — Firmware Option B | Electrical owner | Firmware host tests and Firmware SIL. Link the exact Option B build, the agreed evidence level and the FW-B1 measurement sheet. |
| R4 — UI link loss | UI lead | Operator UI. Link the exact-candidate browser and ROS logs for link loss, stale and UNKNOWN displays. |
| R5 — Independent clean install | Nimish | Independent clean install. Attach the 17 December clean-machine log and exact checkout export. |
| R6 — Visible hold points | Electrical owner and release authority | Hardware design and Documentation. Publish all six hardware hold points and open rulings with an owner in the release notes. |
| R7 — Evidence level per function | Release and QA lead | Documentation and Release decision. Publish the evidence level (L0–L5), revision, receipt link and unverified scope for each function. |
| R8 — Honest counts | Release and QA lead | Applies to all test gates. ENG-07 aggregates exact-candidate results with nonzero test counts and distinguishes PASS, FAIL, SKIP and BLOCKED. |

Navigation, Manipulation, MuJoCo and Isaac Sim, Regression and freeze, and Whole archive retain their own gate criteria and receipts. The release authority reviews those receipts alongside R1–R8 before the final decision.

### R1 Gazebo evidence ledger

Keep the gate Pending until the approved [Manifest #30](https://github.com/openAMRobot/openamrobot-manifest/pull/30) revision and exact-candidate receipts are available. Mohamed supplies the runs. Karthikeyan reconciles the receipts for release review.

| Candidate field | Value |
| --- | --- |
| Approved manifest commit and link | Pending |
| Frozen Upperbody SHA and dispatch ref | Pending |
| Strict workflow Platform SW and Interfaces SHAs | Pending |
| Scene workflow Platform SW main, SIL and Interfaces SHAs | Pending |

Verify the resolved checkout SHAs against the approved configuration before counting either workflow.

Dispatch [Baseline 1 acceptance](https://github.com/openAMRobot/openamr-upperbody-sw/actions/workflows/baseline1-acceptance.yml) five times with `sequence=strict`, `profile=sim-oracle`, `station_approach=1` and `station_alignment=1`. Record both legs and each mission launch attempt. A BLOCKED start is a failed start even if a later attempt passes.

| Dispatch | Run URL and attempt | Leg 1 phases and starts | Leg 2 phases and starts | Strict verdict and BLOCKED reasons |
| --- | --- | --- | --- | --- |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

Pair three distinct strict PASS dispatches with passing [Build 1 scene tests](https://github.com/openAMRobot/openamr-upperbody-sw/actions/workflows/build1-scene-tests.yml) on the same frozen candidate. Record the pairs in order and retain any failed pairs. The strict dispatches can also count in the start ledger.

| Pair | Strict URL and attempt | Scene URL and attempt | scn01 result | Optional rerun URL, attempt and attribution | Verdict |
| --- | --- | --- | --- | --- | --- |
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |

Under [Alex's Option 1 decision](https://github.com/openAMRobot/openamr-upperbody-sw/issues/154#issuecomment-7649801270), allow one scene rerun on the same frozen commit only when the logs confirm the base reached the station, the approach returned status 6, all other checks passed, and the failure is attributable to Platform SW #201 or #207. Keep both receipts and the supporting logs. Count a passing rerun as PASS after rerun. Keep scn01 mandatory and track Upperbody #135, #142 and #147 separately.

Record the final tally of successful starts out of ten, BLOCKED starts, consecutive qualifying pairs, and unresolved issues. R1 requires ten successful starts, zero BLOCKED starts, and three consecutive qualifying pairs.

### R7 evidence ledger and R8 counting

For each function in the task register, record the task ID, exact candidate commit, observed evidence level, receipt URL, verdict and unverified scope. Use the highest level supported by the receipt for that revision. Keep a draft result pending when the evidence is missing or comes from an earlier candidate.

| Level | Evidence |
| --- | --- |
| L0 | Code merged at the recorded commit |
| L1 | Passing host tests |
| L2 | Passing SIL or Renode results |
| L3 | Signed bench record with outputs connected and no load |
| L4 | Signed powered bench record with load under the electrical owner's written session approval |
| L5 | On-robot evidence |

Retain every failed or blocked attempt alongside reruns. Count only executed, passing results toward mandatory gates. Record skipped and blocked cases separately and link their tracking issues. A report in a PR description needs the underlying run or signed receipt before it counts.

## 16 December documentation and qualification freeze

The [current installation guide](https://github.com/openAMRobot/openamrobot-docs/blob/a629e4ab8929fdb01bcf57bf287fa95e16dffe8d/docs/reference/openamrobot-2/digital-twin/rc1/installation.md) identifies Ubuntu 24.04, ROS Jazzy, the pinned bootstrap and the exact-export check. It distinguishes simulation and documents strict Gazebo pinning. Use the [two-runner rc.1 rehearsal](https://github.com/openAMRobot/openamrobot-manifest/actions/runs/47360108481) as a procedural reference. Before signing the RC.2 guide off, compare its prerequisites, commands, strict dependency behavior and expected output against the RC.2 bootstrap and independent receipt. Review operation, architecture and tutorials against the same candidate.

The [Digital Twin media page](https://github.com/openAMRobot/openamrobot-docs/blob/a629e4ab8929fdb01bcf57bf287fa95e16dffe8d/docs/reference/openamrobot-2/digital-twin/media.md) lists no approved video. The documentation owner needs the actual photos and video, their source revision, captions and publication approval. Label simulation captures with the engine and profile. Link the reviewed items from the Documentation gate row.

At freeze, the regression lead records the exact candidate and mandatory test receipts in the gate checklist. Each owner links their receipt at the location named in the checklist. Send missing mandatory evidence and the affected feature to the release authority for an explicit deferral decision.

## 17–18 December receipt handoff

| Receipt | Required contents |
| --- | --- |
| Independent clean-machine install | Independent runner, date, machine and OS, manifest SHA and archive SHA-256, exact checkout export, command log with exit codes, smoke-check results, deviations and verdict. Nimish owns this gate. Attach his run receipt to the checklist. |
| Whole archive acceptance | Independent reviewer, exact artifact URL and SHA-256, checksum and archive validation results, verified contents and exclusions, comparison with the proposed publication artifact, and verdict. Attach commands and output. |
| Final QA decision | Candidate manifest and archive digest, links to all gate receipts, every approved deferral with its owner and reason, and the release authority's dated go/no-go decision. |

Copy each receipt into the qualification PR when the corresponding evidence is available.

```text
Independent clean install
Runner / UTC date:
Machine / OS / profile:
Manifest SHA / archive SHA-256:
Exact checkout export / command and exit-code log:
Runtime smoke results / deviations / verdict:

Independent archive acceptance
Reviewer / UTC date:
Artifact URL / SHA-256 / proposed publication digest:
Checksum, contents, exclusions and reproducibility receipts:
Exceptions / verdict:

Final QA decision
Release authority / UTC date:
Candidate manifest SHA / archive SHA-256:
Gate receipt links:
Approved deferrals, owners and reasons:
Go/no-go:
```

## Upper Body handoff for the UI integration owner

- **#55 combined model.** Head `9fdc93b684856d4eb868f61873b440060ce1b1f2` has software-lead approval. The installed frontend matched all 27 built files. The Gazebo replay verified model delivery, both arms’ live joint readings, and continuous wheels without a false limit warning. Runtime provenance remains unavailable pending an approved producer. [PR](https://github.com/openAMRobot/openamrobot-ui/pull/55)
- **#72 cameras.** The camera-only implementation is merged. Four browser fixture checks passed. Head, wrist and base roles need approved stream and metadata bindings. [PR](https://github.com/openAMRobot/openamrobot-ui/pull/72)
- **#76 telemetry.** Head `a5e7184519ea30693926770264cf9c9f1dc746cf` passed hosted CI and four local state checks. Missing values stay unknown. Bind production fields after owner acceptance. [CI](https://github.com/openAMRobot/openamrobot-ui/actions/runs/46935832947)
- **#77 manipulation.** Head `ced0a4d51fa718776b87db8ca3b5b2431ecc07ae` passed hosted CI and 20 local state checks. Plan, Preview and Execute remain fixture-only while the wire interfaces and runtime services are pending. [CI](https://github.com/openAMRobot/openamrobot-ui/actions/runs/46935895164)
- **#80 and #82 twin and status.** #80 passed hosted simulation at `b16c8fc2093e9b17693a46993149b1a6bdc32a21`. #82 at `fd660bc2f69ea6bd4a29803d3906afc64376a464` passed 65 focused tests and a production build. Its Map panel is opt-in and shares the Reporting adapter. [Twin run](https://github.com/openAMRobot/openamrobot-ui/actions/runs/46933322702) · [Status PR](https://github.com/openAMRobot/openamrobot-ui/pull/82)

Use the #68 merge sequence. Review U05a on 8 December, U05b on 9 December, and U05d on 11 December. If D04 or D12 is still unaccepted on 9 December, use the plan’s fallback of read-only cards and Operate off. Record the decision with the [#68 proposed defaults](https://github.com/openAMRobot/openamrobot-ui/pull/68#issuecomment-7284502979).

## Qualification rehearsal and evidence

Use the [existing twin workflow](https://github.com/openAMRobot/openamrobot-ui/blob/b16c8fc2093e9b17693a46993149b1a6bdc32a21/.github/workflows/twin-e2e.yml) as the reproduction entry point. Its completed rehearsal pinned platform `9865468849003728984af38b6c1fab0577ffbd7d` and interfaces `50ed777be7990edbd3465f33fd97a158e7e3b88b`. It covered build and served bytes, the restricted bridge, connection, Resume, goal cancellation, and simulated Stop and Resume. Candidate link-loss evidence is still required.

1. For the candidate run, record the manifest and repository SHAs, profile, workflow revision and run ID. Confirm the checkout records match before counting results.
2. Run the existing staged and installed frontend comparison, served-byte check, bridge checks and browser flow. Retain the graph snapshot and browser report. Use the workflow’s `check_served_frontend.py --expected ui/web/build --json out/served-frontend.json` step for the served-byte receipt.
3. Have the UI gate owner exercise link loss in the simulator, verify unavailable or stale states and blocked controls, and check that reconnect does not repeat a prior operation. Save the browser trace and ROS logs.
4. Record three full Gazebo regression receipts and ten start receipts against the same candidate. Each start receipt should include the attempt number, readiness result and clean shutdown. Record failed, skipped and blocked attempts explicitly.

## Independent install and archive acceptance

Nimish is the sole clean-install owner under the revised RC.2 plan. Record the first clean-machine run before 11 December, the run on 11 December and the final candidate run on 17 December. The rehearse-and-review runs can use the published rc.1 instructions as a reference. Vignesh verifies the exact archive, and the release QA lead reviews both receipts.

- Give the installer the pinned candidate, published install procedure, expected archive digest and required smoke checks.
- Start from clean Ubuntu 24.04 x86_64 with at least 8 GB RAM and 12 GB free disk. Record disk space before and after, elapsed time to first PASS, the full command log, and the exit codes of the drive and lift smoke scenarios. Record any manual workaround and distinguish PASS, FAIL, SKIP and BLOCKED.
- Have Vignesh independently verify the archive digest, expected contents and exclusions. Compare that digest with the archive Alex is asked to release.
- Attach both receipts to the candidate gate rows. Record the exact failed step for a blocked install or archive mismatch.

### Local rehearsal receipt

On 3 December, a fresh rerun at #80 head `b16c8fc2093e9b17693a46993149b1a6bdc32a21` passed 34 pure checks for the two allowlist profiles and bridge probe. From that checkout:

```powershell
uv run --with pytest --with pyyaml --with websockets python -m pytest -q ros2/src/openamr_ui_package/test/test_rosbridge_allowlist.py ros2/src/openamr_ui_bringup/test/test_twin_profile.py scripts/test_twin_bridge_probe.py
```

This receipt covers local unit checks. The hosted rehearsal linked above covers the running simulation.

## 15 December evidence intake

The gate ledger's Existing evidence column links reference runs. All 13 gates
await candidate receipts. The firmware host and UI CI links cover their own
repository commits. Platform SW SIL and docking are component checks.
The Upperbody scene, emulator and simulators runs cover bcc1ccf1; they do not
establish strict qualification or a recorded Isaac GPU run. The older strict
dispatch and clean-install rehearsal remain historical evidence. Documentation
CI covers the site build. Hardware review, archive and release decision need
their respective human receipts.

Manifest #30 now carries the Upperbody and Interfaces revisions and the
selected Platform SW revision (19c62eb). Record the approved manifest SHA and archive
digest when issued. For R1 keep both attempts and run IDs if the accepted
station-only status 6 exception allows a single scene rerun on the same
candidate. scn01 is mandatory; BLOCKED counts as a failed start.

### Historical station failure

[Upperbody #176](https://github.com/openAMRobot/openamr-upperbody-sw/pull/176)
ran Baseline 1 leg 1 at `960fcfd` on Platform SW `19c62eb`. In
[attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49341274724/attempts/1)
the simulation started, but navigation returned status 6. The final station
turn did not complete, and alignment, grasp approach and retreat then failed.
[Attempt 2](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49341274724/attempts/2)
passed. See the [Platform SW #201 rerun log](https://github.com/openAMRobot/openamr-platform-sw/issues/201#issuecomment-7732334772).

Both attempts are historical evidence outside the frozen R1 tally. The
approved single rerun is for eligible Build 1 scene failures. It does not
apply to strict Baseline 1 mission legs.

### First hosted R1 dispatches, 15 December

Both runs use Upperbody `bcc1ccf1c4a8e6a977cbef5588ac9ffc94e0ae6c` from
`release/v2.0.0-rc.2-r1`, Platform SW `19c62eb7dc374c442bcc93a541002bb460cce206`
and Interfaces `50ed777be7990edbd3465f33fd97a158e7e3b88b`.

| Workflow | Attempt | Receipt | Verdict |
| --- | --- | --- | --- |
| Baseline 1 strict, two legs | 1 | [49544846099](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49544846099/attempts/1) | PASS, both legs and strict verdict |
| Build 1 scenes, qualification path | 1 | [49544854148](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49544854148/attempts/1) | PASS on first attempt |

The scene dispatch received Manifest `fcbec890ced2af6b0f4948d304981cf167ccc2f1`
as `qualification_manifest_sha`. Strict acceptance uses the dependency pins
embedded in its workflow. Retain the original receipt for every failed or
BLOCKED attempt and append any eligible rerun receipt separately.

### Remaining R1 dispatches, 15 December

Submission order identifies the planned regression pairs. A pair counts after
both verdicts and the start receipts are checked. The scene runs use the same
qualification manifest SHA as the first pair.

| Dispatch | Original receipt | Verdict |
| --- | --- | --- |
| Strict dispatch 2 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49561968428/attempts/1) | PASS |
| Qualification scene run 2 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49561975578/attempts/1) | PASS |
| Strict dispatch 3 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49561982987/attempts/1) | BLOCKED, leg 2 no ROS /clock on all three mission tries |
| Qualification scene run 3 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49561991547/attempts/1) | PASS |
| Strict dispatch 4 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49561999340/attempts/1) | Pending |
| Strict dispatch 5 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49562006671/attempts/1) | PASS |

Strict dispatch 3 leg 1 passed 8/8. [Leg 2](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49561982987/job/152624980458) stopped before phase 1 on each mission try, as recorded by the strict verdict. Keep the original receipt and all three BLOCKED starts under [Upperbody #135](https://github.com/openAMRobot/openamr-upperbody-sw/issues/135). Scene run 3 passed, but the pair does not qualify. The zero-BLOCKED criterion was not met in this batch.

### R1 batch 1 final result and batch 2 receipts

Batch 1 used manifest `fcbec890ced2af6b0f4948d304981cf167ccc2f1`. Its
[strict dispatch 4](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49561999340/attempts/1)
finished PASS. Batch 1 closed with four of five strict dispatches passing
and three of three scenes passing. Dispatch 3 had one BLOCKED leg. Gazebo
stalled at simulation time 0.003 s on all three mission tries on the same
runner, as reported by the gate owner. The original receipts above remain
part of the batch record.

Batch 2 starts with zero credited starts and regression pairs. It uses
Upperbody `bcc1ccf1c4a8e6a977cbef5588ac9ffc94e0ae6c` from
`release/v2.0.0-rc.2-r1` and manifest `9eac7427c7f9a52152c007badda61732ba87d6e7`
for scene qualification. Strict dispatches use the workflow dependency pins.

| Dispatch | Original receipt | Verdict |
| --- | --- | --- |
| Strict dispatch 1 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49585298668/attempts/1) | FAIL. Leg 2 stopped 0.2465 m from the station on retreat, below the 0.25 m minimum. |
| Qualification scene run 1 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49585313726/attempts/1) | PASS |
| Strict dispatch 2 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49585326945/attempts/1) | PASS |
| Qualification scene run 2 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49585335504/attempts/1) | PASS |
| Strict dispatch 3 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49585347362/attempts/1) | FAIL. Attempt 1 is the batch result. Leg 1 setup received HTTP 403 from packages.microsoft.com after 28 s. [Attempt 2](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49585347362/attempts/2) and [attempt 3](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49585347362/attempts/3) remain as historical receipts outside the tally. |
| Qualification scene run 3 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49604013498/attempts/1) | Pending |
| Strict dispatch 4 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49585358326/attempts/1) | FAIL. Leg 1 retreat forward drive ended with status 6. |
| Strict dispatch 5 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49585366116/attempts/1) | PASS |

The Batch 2 retreat failures are tracked on [Platform SW #201](https://github.com/openAMRobot/openamr-platform-sw/issues/201).

### R1 batch 3 strict dispatches

This batch starts from zero on `release/v2.0.0-rc.2-r1` at Upperbody
`bcc1ccf1c4a8e6a977cbef5588ac9ffc94e0ae6c`. The current manifest is
`9eac7427c7f9a52152c007badda61732ba87d6e7`. The strict workflow uses its
embedded Platform SW and Interfaces pins. Keep every original attempt
in the ledger and count only attempt 1 for each workflow run.

| Dispatch | Original receipt | Verdict |
| --- | --- | --- |
| 1 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49632074172/attempts/1) | PASS, both legs, zero BLOCKED tries |
| 2 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49632083334/attempts/1) | PASS, both legs, zero BLOCKED tries |
| 3 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49632090813/attempts/1) | PASS, both legs, zero BLOCKED tries |
| 4 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49632103747/attempts/1) | PASS, both legs, zero BLOCKED tries |
| 5 | [Attempt 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49632111574/attempts/1) | PASS, both legs, zero BLOCKED tries |

Batch 3 met the strict-start criterion with 10 successful starts and zero BLOCKED tries. All five workflows passed on attempt 1.

### Retreat fix verification, 16 December

The verification for Upperbody #178 ran at
`22446603887f0c6382b64fe327d65f1821e6ae74`. These legs are outside the R1
tally. The earlier Batch 3 receipts remain associated with `bcc1ccf`.

| Run | Leg 1 | Leg 2 |
| --- | --- | --- |
| [49762036616](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49762036616) | PASS, 8/8 | PASS, 8/8 |
| [49762053227](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49762053227) | Setup failed with Microsoft apt HTTP 403. Mission did not run. | PASS, 8/8 |
| [49762069383](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49762069383) | PASS, 8/8 | PASS, 8/8 |

The five executed legs passed the 0.25 to 0.35 m retreat guard. Four were
inside the narrower 0.27 to 0.29 m verification target and one reached
0.29031 m. See [Mohamed’s verification report](https://github.com/openAMRobot/openamr-upperbody-sw/pull/178#issuecomment-7767469046).
The approved R1 candidate and freeze record are below.

[APT setup validation](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49801761249) passed on Upperbody `8febfebb683da968613a78b8aad6aed39c23aeec`. The Microsoft source cleanup and ROS Jazzy setup succeeded, and the single diagnostic leg passed. This run is outside R1.

### Draft RC.2 release notes — known UI issues

The bench used UI `8b50f1a6`. RC.2 pins UI
`1195aacecc6ceec0e4cd6ca95b4fd5c79a88afd3`. The [six intervening commits](https://github.com/openAMRobot/openamrobot-ui/compare/8b50f1a6...1195aac)
contain no fixes for the reported behaviors, so carry the bench findings
forward as known issues for the pinned UI. These observations came from
the bench revision. UI main advanced to `36a9470` with [UI #97](https://github.com/openAMRobot/openamrobot-ui/pull/97).
The RC.2 UI pin stays at `1195aac`.

| Issue | Operator-visible behavior |
| --- | --- |
| [UI #100](https://github.com/openAMRobot/openamrobot-ui/issues/100) | The enabled Laser layer draws nothing at its default 32% opacity. |
| [UI #101](https://github.com/openAMRobot/openamrobot-ui/issues/101) | The platform clamps reverse to zero without UI feedback. |
| [UI #102](https://github.com/openAMRobot/openamrobot-ui/issues/102) | Stop (software) during a goal is displayed as red Failed. |
| [UI #103](https://github.com/openAMRobot/openamrobot-ui/issues/103) | The goal marker stays on the map after the goal ends. |
| [UI #104](https://github.com/openAMRobot/openamrobot-ui/issues/104) | A new waypoint replaces the previous one, saved routes disappear after a tab switch, names with underscores are rejected, and there is no Run control. |
| [UI #105](https://github.com/openAMRobot/openamrobot-ui/issues/105) | Dock stays enabled with docking disabled and can get stuck on Final approach. |
| [UI #106](https://github.com/openAMRobot/openamrobot-ui/issues/106) | The top bar continues to show Connected during link loss. |
| [UI #107](https://github.com/openAMRobot/openamrobot-ui/issues/107) | After reconnect, the UI shows Navigating for a goal that already succeeded. |
| [UI #108](https://github.com/openAMRobot/openamrobot-ui/issues/108) | Health Centre scan and odometry rates differ from the rates measured on the ROS topics. |
| [UI #109](https://github.com/openAMRobot/openamrobot-ui/issues/109) | With no AMCL pose, the Map shows an estimated position of -0.00, -0.00 m. |
| [UI #110](https://github.com/openAMRobot/openamrobot-ui/issues/110) | The Map shows RGB Sim with the camera off and a dash for battery when no battery status is published. |

### Frozen R1 qualification inputs

Freeze recorded **2026-12-17 11:04:00 UTC** (12:04:00 CET).

- [Manifest #30 frozen R1 snapshot](https://github.com/openAMRobot/openamrobot-manifest/commit/45b2f2f7e95fdae244b509807b5c6d96b9385106): `45b2f2f7e95fdae244b509807b5c6d96b9385106`.
- Upperbody: `a2426e0a5fd5e08362baad5b843b7c3b72cf1c21` on `release/v2.0.0-rc.2-r1`.
- Platform SW: `19c62eb7dc374c442bcc93a541002bb460cce206`. Interfaces: `50ed777be7990edbd3465f33fd97a158e7e3b88b`.
- Rehearsals passed on attempt 1: [Baseline 1](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49843304557) and [Build 1 scenes](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/49843310983). These runs and the earlier batches remain historical receipts outside the new tally.

R1 starts from zero. Keep every attempt and verdict. A BLOCKED start counts as a failure. The approved scene-only exception allows one rerun for a qualifying #201/#207 result on the same candidate, with both attempts retained.

### Draft RC.2 release notes — known platform issue

- [Platform SW #253](https://github.com/openAMRobot/openamr-platform-sw/issues/253). A Stop during the forward stage of the retreat stops the base at once, but the goal is not cancelled. It ends ABORTED after about 12 s, and Resume is refused until then. Kunal observed the base come to rest within 0.25 s and 15 mm in three candidate runs on Upperbody `a2426e0` and Platform SW `19c62eb`. The fix is deferred until after RC.2 alongside the link-loss change.

### Frozen-candidate R1 dispatches, 17 December

| Dispatch | Attempt 1 receipt | Verdict |
| --- | --- | --- |
| Strict 1 | [50038084494](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/50038084494/attempts/1) | PASS. Both legs passed 8/8 on mission try 1, with zero BLOCKED starts. Retreat: 0.27955 / 0.28018 m. |
| Strict 2 | [50038117815](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/50038117815/attempts/1) | PASS. Both legs passed 8/8 on mission try 1, with zero BLOCKED starts. Retreat: 0.28113 / 0.27248 m. |
| Strict 3 | [50038123483](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/50038123483/attempts/1) | PASS. Both legs passed 8/8 on mission try 1, with zero BLOCKED starts. Retreat: 0.28381 / 0.28111 m. |
| Strict 4 | [50038129890](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/50038129890/attempts/1) | PASS. Both legs passed 8/8 on mission try 1, with zero BLOCKED starts. Retreat: 0.28223 / 0.28205 m. |
| Strict 5 | [50038135479](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/50038135479/attempts/1) | PASS. Both legs passed 8/8 on mission try 1, with zero BLOCKED starts. Retreat: 0.27938 / 0.27932 m. |
| Scene 1 | [50038141428](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/50038141428/attempts/1) | PASS on attempt 1. No rerun. 438 passed, zero failed, BLOCKED or skipped, and one XFAIL (#126). |
| Scene 2 | [50038147803](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/50038147803/attempts/1) | CANCELLED in the GitHub concurrency queue. All six lanes were cancelled before any steps ran. The R1 scene result recorded FAIL (SCENE: cancelled). Retained as a cancelled receipt outside the three completed passes. |
| Scene 3 | [50038153587](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/50038153587/attempts/1) | PASS on attempt 1. No rerun. 438 passed, zero failed, BLOCKED or skipped, and one XFAIL (#126). |
| Scene 2 replacement | [50099356565](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/50099356565/attempts/1) | PASS on attempt 1. No rerun. 438 passed and one XFAIL (#126). |

Scene 3 displaced Scene 2 from the per-lane queue. Keep the original cancelled receipt. Before each new scene dispatch on the same ref, inspect the previous run's six initial lanes and wait until each is in progress or completed. Wait for any automatic Option 1 rerun to finish as well. If the queue state is uncertain, wait for the full workflow to finish.

Mohamed's [first-attempt log review](https://github.com/openAMRobot/openamrobot-manifest/pull/30#issuecomment-7810791871) confirms all ten strict starts passed and all twelve executed scene lanes verified the frozen pins. The APT cleanup ran in the ten legs and twelve lanes without a Microsoft source or apt fetch error. The strict-start criterion is met. Alex accepted three completed regression passes. Strict dispatches 1, 2 and 3 pair with Scene 1, Scene 3 and the replacement on the same frozen inputs. The R1 criterion is met for this candidate. These are simulation results.

### Supporting workflows on the frozen Upperbody candidate

These runs support other qualification gates and are outside the R1 tally. Counts below come from the [candidate log review](https://github.com/openAMRobot/openamrobot-manifest/pull/30#issuecomment-7812616274). Gate-owner dispositions remain pending.

| Workflow | Candidate run | GitHub status at recording |
| --- | --- | --- |
| Model tests A7 | [50097613851](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/50097613851) | 302 discovered, 3 skipped, 299 executed, zero failed. |
| Simulators | [50097635485](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/50097635485) | MuJoCo: 175 passed and 2 XFAIL. Both models match the lock. Isaac was skipped because no GPU runner was available. |
| OpenArm emulator | [50097657204](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/50097657204) | 61 passed, zero failed, BLOCKED or skipped. |
| xacro lock reproduction | [50097678945](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/50097678945) | 35/35 entries reproduced. The altered-hash negative control was detected. |

Other pinned-revision receipts from the same review:

- Platform SW `19c62eb`: [SIL](https://github.com/openAMRobot/openamr-platform-sw/actions/runs/49166456104) and [docking](https://github.com/openAMRobot/openamr-platform-sw/actions/runs/49166456099) passed. Detailed counts were not reviewed.
- Interfaces `50ed777`: [ROS 2 Jazzy](https://github.com/openAMRobot/openamrobot-interfaces/actions/runs/43719936844) passed.
- Operator UI `1195aac`: [CI](https://github.com/openAMRobot/openamrobot-ui/actions/runs/49336305453) recorded 252 web tests passed, 50 ROS tests with 5 skipped and no errors or failures, and 54 route smoke tests passed. The external Markdown link check passed on attempt 2. Candidate link-loss evidence remains pending.

### R1–R8 decision matrix, 18 December

| Criterion | Owner | Remaining work | Target | Evidence |
| --- | --- | --- | --- | --- |
| R1 Gazebo | Mohamed and Karthikeyan | Complete on the frozen snapshot. Assess affected reruns after any candidate change. | 18 Dec | [Replacement scene PASS](https://github.com/openAMRobot/openamr-upperbody-sw/actions/runs/50099356565) and strict receipts above |
| R2 Firmware Option A | Evans | Attach exact build and drive SIL evidence with evidence level. | Before release decision | [Platform SIL reference](https://github.com/openAMRobot/openamr-platform-sw/actions/runs/49166456104) |
| R3 Firmware Option B | Evans | Attach exact build, measurement sheet and evidence level or obtain explicit deferral. | Before release decision | Firmware host and SIL rows in gate ledger |
| R4 Operator UI link loss | Mohammad, Nikolai and Parth | Review targeted #111 backport, verify affected browser and ROS checks and rerun link loss on the candidate. C7 is an agreed RC.2 known limitation. Robot-side cancellation is deferred to after RC.2. | Owner ETA pending | [Candidate simulation receipt](https://github.com/openAMRobot/openamrobot-manifest/pull/30#issuecomment-7819951821), [UI coordination](https://github.com/openAMRobot/openamrobot-ui/pull/111#issuecomment-7827665886), [C7 contract proposal](https://github.com/openAMRobot/openamrobot-interfaces/issues/51) |
| R5 Independent clean install | Nimish | Fresh-VM bootstrap and launch passed. Review the mixed smoke results for gate disposition. | Before release decision | [Independent receipt](https://github.com/openAMRobot/openamrobot-release/pull/26#issuecomment-7866690713) |
| R6 Visible hold points | Evans, Anand and Alex | Verify all six hold points and owner rulings in the release notes. The 33 archive exclusions are packaging scope. | Before publication | [Qualification checklist](https://github.com/openAMRobot/openamrobot-release/pull/26) and [packaging #28](https://github.com/openAMRobot/openamrobot-release/pull/28) |
| R7 Evidence per function | Karthikeyan and gate owners | Enter level, exact SHA, receipt and unverified scope per function. Keep incomplete entries Pending. The frozen Isaac GPU import failed. Record the separate simulation-tools fix revision in the receipt. | Before release decision | [Isaac and UI candidate receipts](https://github.com/openAMRobot/openamrobot-manifest/pull/30#issuecomment-7819951821) |
| R8 Honest counts | Karthikeyan and gate owners | Collect remaining exact-candidate counts, skips and failures. Confirm archive redistribution, confidentiality and licensing and obtain independent acceptance from Vignesh. | After candidate artifact and before publication | [RC.2 packaging run](https://github.com/openAMRobot/openamrobot-release/actions/runs/50107275813), supporting counts above |

Manifest #30 landed at `881272233a821cf2e519cf28a3acff6da5f34792`. Its release inventory matches the R1 snapshot byte for byte. Alex approved carrying over the 33 exact-path exclusions for archive packaging. Preserve the public inventory and original references. If pins change, regenerate the source lock, check manifest parity and rebuild twice before recording the new ZIP SHA-256. The independent archive receipt must identify the resulting digest.

Hosted packaging attempt 2 passed manifest parity, two byte-identical builds, integrity for 3,448 files, and sidecar verification. [Candidate ZIP and sidecar](https://github.com/openAMRobot/openamrobot-release/actions/runs/50107275813/artifacts/17186421596). Source ZIP SHA-256: f77c5c04d96e3e5ee52ae97b54bfa72a586b56c8c9f2e3f4caec9a248f803727. Independent archive acceptance and redistribution, confidentiality and license review are pending.

### Navigation gate on frozen Platform SW, 20 December

The gate does not pass as written on Platform SW `19c62eb`. The [navigation report](https://github.com/openAMRobot/openamrobot-release/pull/26#issuecomment-7884374511) and [correction](https://github.com/openAMRobot/openamrobot-release/pull/26#issuecomment-7884614671) record simulation and CI evidence.

- PB-NAV-01 through PB-NAV-03 pass. The three required station-alignment lanes verified that collision_monitor was the only publisher of /cmd_vel at the candidate pin. The non-required Fast DDS lane failed and remains tracked under Platform SW #197.
- PB-NAV-06 has three passing local synthetic 50 Hz replay runs using the candidate EKF configuration. [Platform SW #263](https://github.com/openAMRobot/openamr-platform-sw/pull/263) adds the test. The 2.0 firmware rate and hardware behavior still lack evidence.
- PB-NAV-04, PB-NAV-05, PB-NAV-07 and PB-NAV-08 remain unmet. See the 22 December disposition below for per-layer limits, the arm interlock, NAV-11/12/13 and simulated docking. The bench fixes under review are for main after RC.2.

### Independent RC.2 install and launch receipt

[Nimish's fresh-VM receipt](https://github.com/openAMRobot/openamrobot-release/pull/26#issuecomment-7866690713) used Ubuntu 24.04 and the six-repository Digital Twin profile at manifest commit 73df76db7d741a1a93218995ca2b07e5bfef6fbf. Bootstrap passed all 6 steps with exact-export and package-provider checks, built 17 packages, and took 21m30s. Gazebo and RViz launched and relaunched in under 5 s.

- scn01_drive: FAIL / PASS / FAIL / PASS. The first failure was a Nav2 status 6 with unknown cause. The third run reused the previous launch and found software Stop already RUNNING.
- Nimish reported additional scenarios to Alex, with mostly FAIL on the slow VM (real-time factor about 0.01 to 0.05). Use the scenario journal for individual verdicts.
- Nimish identified the short recording as the first 60 s of the failed first drive run. It shows startup only.
- The earlier full-inventory attempt failed at duplicate openamr_ui_msgs discovery. Keep that receipt. The fresh-VM run is source-profile evidence. Archive acceptance and the overall release disposition remain separate.

### Agreed RC.2 known limitations, 21 December

- **Autonomous link loss (C7).** On the reported candidate test, the robot continued and finished its goal after the controlling UI disconnected. Alex accepted this known limitation for RC.2. Robot-side cancellation follows after RC.2 through [Interfaces #51](https://github.com/openAMRobot/openamrobot-interfaces/issues/51) and [Platform SW #253](https://github.com/openAMRobot/openamr-platform-sw/issues/253). The client qualification remains separate.
- **Isaac Sim.** Frozen Upperbody stays at `a2426e0`. Preserve the failed GPU import on that revision. The separate simulation-tools fix is in [Upperbody #183](https://github.com/openAMRobot/openamr-upperbody-sw/pull/183), with `1723230` identified for the fix receipt. Cite both revisions and attribute each result to the revision tested.
- **Experimental AI policy.** Simulation only and off on hardware. S14 remains **FAIL**, with 76 of 100 and 22 palm contacts as reported.
- **Gamepad detection.** [UI #122](https://github.com/openAMRobot/openamrobot-ui/issues/122) remains a known limitation in the RC.2 pin. The fix is on UI main. Mohammad confirmed `5d4838e7` for the RC.2 repin. The proposed inventory change is in [Manifest #39](https://github.com/openAMRobot/openamrobot-manifest/pull/39).

### R4 Check C and Isaac GPU follow-up

[Check C](https://github.com/openAMRobot/openamrobot-interfaces/issues/51#issuecomment-7896635985) confirms UI `5d4838e7` for the RC.2 candidate. Preserve C5 iii as FAIL. With the replace dialog open about 60 s, the client sent a goal after software Stop had been pressed on a second screen. The platform refused all eight submissions and the robot did not move. [UI #127](https://github.com/openAMRobot/openamrobot-ui/issues/127) tracks the client fix and retest. [UI #128](https://github.com/openAMRobot/openamrobot-ui/issues/128) tracks the saved-waypoint click that can send a goal even with Goal mode off, reproduced on both UI revisions. C7 remains a separate known limitation. Rebuild and independently review the archive for the repin. Existing R1 results remain applicable.

[Isaac run H](https://github.com/openAMRobot/openamr-upperbody-sw/issues/180#issuecomment-7896642599) passed GPU import and USD checks for bp000 and bp050 with 636 checks per configuration, zero failures, and two declared mimic-finger limit differences ([Upperbody #187](https://github.com/openAMRobot/openamr-upperbody-sw/issues/187)). It used the frozen Upperbody `a2426e0` plus the simulation-tools overlay from `1723230` ([Upperbody #183](https://github.com/openAMRobot/openamr-upperbody-sw/pull/183)). Keep the original frozen-candidate GPU failure. Run H verifies import and USD checks on the overlay, with physics behavior untested. The Upperbody pin stays fixed.

Repin packaging rehearsal: Release #28 at 0d41c9d matched all 14 repositories in Manifest #39 at 3bca6d5. Two independent local fetch/build runs each verified 3,457 files and produced source ZIP SHA-256 05499a093d167b0beb03ee153fd0b9393e2a65f6d6101abfc31f90a4d41e234f. Hosted parity against manifest main and independent acceptance of the resulting hosted artifact remain pending.

### Release-owner disposition and publication hold

Publication is on hold until qualification is complete or outstanding features have an explicit release-owner disposition and the final ZIP has independent acceptance.

| Item | Disposition | Owner | Follow-up checkpoint |
| --- | --- | --- | --- |
| UI repin and affected controls | [Manifest #39](https://github.com/openAMRobot/openamrobot-manifest/pull/39) merged the [confirmed UI SHA](https://github.com/openAMRobot/openamrobot-interfaces/issues/51#issuecomment-7959498412) `283169cc802b20c91a1f00d1880d572fded68d73`. This pin fixes UI #127 and #128, so the proposed exclusions for goal replacement and saved-waypoint goal sending based on those issues do not apply. Retain the four UI limitations below and the historical Check C failure with all eight platform refusals. | Mohammad and Nikolai for evidence, Karthikeyan for the pin | Confirmed and merged |
| C7 autonomous goal cancellation | Deferred beyond RC.2 under Interfaces #51 and Platform #253. Retain the observed continued-goal result. | Mohammad and platform team | Review at 22 December checkpoint. Implementation date pending |
| Remaining manipulation and firmware dispositions | Keep recorded failures and blocked results. Alex must record explicit feature dispositions before publication. Owner receipts and follow-up dates belong here as confirmed. | Alex with Kunal, Om and Evans | Review at 22 December checkpoint |
| Isaac simulation | Record the failed frozen-only import and the successful overlay import and USD checks. Physics validation remains open. | Manas and Mohammad | Review at 22 December checkpoint. Physics validation date pending |
| Archive acceptance | Release #28 is synced, source lock and parity checks passed, and both hosted builds match the third-machine receipt below. Vignesh's independent checks of the exact ZIP, SHA-256, licensing, redistribution and confidentiality are pending. The 33 exclusions apply to packaging only. | Karthikeyan and Vignesh | Before publication |

Keep Platform SW 19c62eb and Upperbody a2426e0 frozen. The cancelled Scene 2 receipt remains outside the three completed R1 passes. The Tuesday checkpoint is for disposition and ownership tracking. It does not set implementation deadlines.

### Navigation disposition, 22 December

[Kunal relayed Alex's decision](https://github.com/openAMRobot/openamrobot-release/pull/26#issuecomment-7934116199). Platform SW stays at `19c62eb`.

- PB-NAV-01 through 03: accepted as passed.
- PB-NAV-04: known limitation. Against the 0.5 m/s ceiling and 1.5 m/s² deceleration target, Nav2 and the smoother report 0.20 m/s and 2.5 m/s². Docking reports 0.10 m/s with no deceleration setting and bypasses the smoother. Gazebo DiffDrive reports 1.0 m/s and 0.5 m/s². The ZLAC emulator reports 10.26 m/s and 20.53 m/s², with ramp references unconfirmed. [Platform #172](https://github.com/openAMRobot/openamr-platform-sw/issues/172).
- PB-NAV-05: deferred. Physical base motion with arms fitted requires the implemented interlock and fresh valid STOWED from both arms. Unknown, stale and CARRY inhibit motion, with no automatic resume. [Platform #234](https://github.com/openAMRobot/openamr-platform-sw/issues/234).
- PB-NAV-06: synthetic EKF evidence only. Hardware rates remain unverified and [#263](https://github.com/openAMRobot/openamr-platform-sw/pull/263) awaits review.
- PB-NAV-07: known limitations. Station approach can stop short and abort ([#201](https://github.com/openAMRobot/openamr-platform-sw/issues/201)). Corner clearance fell below target in about one in five launches, with a minimum of 0.061 m and no contact ([#203](https://github.com/openAMRobot/openamr-platform-sw/issues/203)). Drive resumed after an aborted cancel in three of twelve launches ([#207](https://github.com/openAMRobot/openamr-platform-sw/issues/207)). The #203 and #207 rates are from November RC.1 candidates. The frozen RC.2 strict Baseline 1 result is five of five.
- PB-NAV-08: simulated docking remains a limitation. [Platform #249](https://github.com/openAMRobot/openamr-platform-sw/pull/249) follows normal review.
- ENG-06 goal link loss: unmet on the candidate. Variant B remains tracked in [Interfaces #51](https://github.com/openAMRobot/openamrobot-interfaces/issues/51).

Kunal tracks the bench fixes for January. The navigation gate has documented dispositions and remains short of a full pass.

### RC.2 release-note draft — Digital Twin installation

The Digital Twin installer uses the Gazebo builds tested for RC.2. If the current ROS apt index no longer carries them, it uses the dated ROS snapshot of **16 November 2026** for the Gazebo install step and removes the temporary apt source, signing key and preference afterward. The snapshot service retains dated snapshots for at least six months. If the tested builds are unavailable from both sources, the default installer warns before installing current builds, whose use with RC.2 remains unqualified. Strict mode stops with an error.

Both hosted strict clean installs passed, with all 17 Gazebo package versions matching the 20 December baseline. This receipt covers the Digital Twin install and demos. [Manifest fix](https://github.com/openAMRobot/openamrobot-manifest/pull/41) — [Hosted CI](https://github.com/openAMRobot/openamrobot-manifest/actions/runs/51573822789) — [Tracking issue](https://github.com/openAMRobot/openamrobot-manifest/issues/40)

### RC.2 release-note draft — known Operator UI limitations

- After a page reload, sending a new navigation goal can replace the active goal without confirmation. [UI #136](https://github.com/openAMRobot/openamrobot-ui/issues/136)
- After a long browser freeze, the Navigation card can show `Unknown` while the robot continues the goal.
- If the UI connection drops during a navigation goal, the robot continues executing it and can finish it. [Interfaces #51](https://github.com/openAMRobot/openamrobot-interfaces/issues/51)
- Goal counters, the event log and notifications can group several goals with the same result as one. [UI #137](https://github.com/openAMRobot/openamrobot-ui/issues/137)

### RC.2 candidate archive reproducibility receipt

Release #28 at `6faf0f949d40b835ebb64d689f57c8875f3ac86a` matches Manifest main at `52ac8f3fe0a8253654a8bff381a5fa369ff7ad24`. Both [hosted builds](https://github.com/openAMRobot/openamrobot-release/actions/runs/51625487770) passed manifest parity, archive validation and byte comparison. The [third build on another machine](https://github.com/openAMRobot/openamrobot-manifest/issues/40#issuecomment-8045689166) fetched all 14 pinned sources again and verified 3,461 files. Its SHA-256 exactly matches both hosted sidecars:

`2071c274fca173a577d057e2d8aff3771aae32b01901ce2866e04813e04abec6`

The [hosted candidate ZIP and sidecar](https://github.com/openAMRobot/openamrobot-release/actions/runs/51625487770/artifacts/17782724658) await Vignesh's independent acceptance. The third-machine review identified nine internal Drive references to disposition and left redistribution rights for CAD, pictures and image-only drawings unverified.
