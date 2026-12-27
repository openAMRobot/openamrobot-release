# v2.0.0-rc.2 publication sheet

Target 26 December 2026. Scope is software and simulation. Alex's conditional GO applies to the final artifact with these component pins. [26 release decision](https://github.com/openAMRobot/openamrobot-release/pull/26#issuecomment-8051582357)

## Candidate

- Manifest: `52ac8f3fe0a8253654a8bff381a5fa369ff7ad24`
- Platform SW: `19c62eb7dc374c442bcc93a541002bb460cce206`
- Upperbody SW: `a2426e0a5fd5e08362baad5b843b7c3b72cf1c21`
- Interfaces: `50ed777be7990edbd3465f33fd97a158e7e3b88b`
- Operator UI: `283169cc802b20c91a1f00d1880d572fded68d73`
- Packaging: Release #28 at `259b93fc4310928515a34ad7194bcd61c8497adb`, with 37 exact-path exclusions and 3,457 verified files.
- ZIP: `OpenAMRobot-v2.0.0-rc.2-source.zip`
- SHA-256: `201c9bb1ced1e1f5e718e9c730ee542c7cee7133b3a723834ad1df0f1b421b0f`
- [Hosted ZIP and sidecar](https://github.com/openAMRobot/openamrobot-release/actions/runs/52000898330/artifacts/17932582378) and [passing double build](https://github.com/openAMRobot/openamrobot-release/actions/runs/52000898330).

## Publication checks

| Check | Owner | Status and evidence |
| --- | --- | --- |
| Exact UI candidate and link-loss tests | Mohammad, Nikolai, Parth | Accepted with four known limitations. [CI](https://github.com/openAMRobot/openamrobot-ui/actions/runs/51701533951) passed on the test merge into the pinned commit. |
| Independent clean install | Nimish | [PASS for strict bootstrap and launch](https://github.com/openAMRobot/openamrobot-release/pull/26#issuecomment-8073129732) on a fresh VM at Manifest `52ac8f3`. A separate [scn01_drive run passed](https://github.com/openAMRobot/openamrobot-release/pull/26#issuecomment-8074251673) on the same VM and install. |
| Archive reproducibility | Karthikeyan | PASS. Both hosted sidecars match the expected digest above. |
| Independent archive acceptance | Nimish | [PASS: accepted the rebuilt ZIP and exact digest](https://github.com/openAMRobot/openamrobot-release/pull/26#issuecomment-8103676929). The repeat check verified 3,457 files and confirmed the camera image was the only payload removal. |
| Final release notes and hold points | Anand, Karthikeyan, Evans, Alex | Pending final [Docs #154](https://github.com/openAMRobot/openamrobot-docs/pull/154) and agreement on the six hardware hold points. |
| Software-lead recommendation | Mohammad | Recommendation received per the software-lead handoff. Release discussion in [Release #26](https://github.com/openAMRobot/openamrobot-release/pull/26). |
| Tag and publish | Alex and Karthikeyan | Pending completion of the conditional GO items. |

See the [gate ledger](../../docs/rc2-qualification/gates.csv) and [handoff](https://github.com/openAMRobot/openamrobot-manifest/issues/43) for scope and deferrals.

Before publishing, verify the downloaded sidecar with `sha256sum -c OpenAMRobot-v2.0.0-rc.2-source.zip.sha256`, compare it to the digest above, and use that ZIP and sidecar with the final notes for the GitHub pre-release. Record the tag commit and public release link in Release #26. A component pin change requires a new release-owner decision.

## Tag preparation

Tag name: `v2.0.0-rc.2`. Use the release commit on `openamrobot-release/main` after packaging PR #28 lands. Verify that the commit contains the same RC.2 manifest, source lock and exclusion list as the accepted packaging head `259b93f`, and that its archive digest matches the accepted value above. Record that commit SHA as the tag target. The tag is prepared for creation once the publication checks above are complete.
