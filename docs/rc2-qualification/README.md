# RC.2 qualification and handoff

The 18 December release decision uses evidence from the exact candidate. Keep the candidate ref or digest blank until frozen. Existing evidence in the gate checklist records prior runs. At the 16 December qualification freeze, record any feature without mandatory passing evidence for the release authority?s decision.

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

The board and dated gate name different clean-install runners. Confirm one independent installer before 17 December. The archive acceptance owner verifies the exact archive, and the release QA lead reviews the evidence.

- Give the installer the pinned candidate, published install procedure, expected archive digest and required smoke checks.
- Start from a clean machine or fresh environment. Record the OS, dependency versions, command log, exit codes, every manual workaround and the resulting runtime smoke checks.
- Have Vignesh independently verify the archive digest, expected contents and exclusions. Compare that digest with the archive Alex is asked to release.
- Attach both receipts to the candidate gate rows. Record the exact failed step for a blocked install or archive mismatch.

### Local rehearsal receipt

On 3 December, a fresh rerun at #80 head `b16c8fc2093e9b17693a46993149b1a6bdc32a21` passed 34 pure checks for the two allowlist profiles and bridge probe. From that checkout:

```powershell
uv run --with pytest --with pyyaml --with websockets python -m pytest -q ros2/src/openamr_ui_package/test/test_rosbridge_allowlist.py ros2/src/openamr_ui_bringup/test/test_twin_profile.py scripts/test_twin_bridge_probe.py
```

This receipt covers local unit checks. The hosted rehearsal linked above covers the running simulation.
