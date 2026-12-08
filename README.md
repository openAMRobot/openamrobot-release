> For the SHA-pinned **v2.0.0-rc.1 candidate builder**, see [RC1_RELEASE.md](RC1_RELEASE.md).

# OpenAMRobot v0.0.1

For the pending navigation release-install gate, see
[pinned installation and troubleshooting](docs/navigation-install.md).
This candidate validation does not change the historical v0.0.1 release.

> [!TIP]
> **Join the team.** This repository is part of the OpenAMRobot track **QA, DevOps and releases**. CI, integration tests and the release bundle that turns a dozen repositories into one robot people can install. Most tasks start in simulation, no hardware needed. Take a [good first issue](https://github.com/search?q=org%3AopenAMRobot+label%3A%22good+first+issue%22+state%3Aopen&type=issues), open a draft pull request, and grow from one issue to owning a module. A maintainer answers within two working days, and contributors are credited on the [Team page](https://botshare.ai/team).
>
> **[See all ten tracks →](https://botshare.ai/contribute)** · **[Contributing guide →](CONTRIBUTING.md)**

The first public release of the OpenAMRobot platform.

This release is a frozen snapshot of the OpenAMRobot ecosystem, containing all repositories required to study, build, modify, reproduce, and extend the platform.

---

# How releases work

This repository is the ground truth for OpenAMRobot releases. Each release is a GitHub release here with an immutable source archive of every component repository, a `MANIFEST.json` that records the exact commit and archive checksum of each component, and `checksums.sha256` for every file. A published release is never edited; a correction is a new release.

Component repositories carry a tag with the same version (for example `v0.0.1`) on the commit that `MANIFEST.json` records. These tags are for navigation only: they let you open a component at its release state directly. If a component tag and this repository's archive ever disagree, the archive is authoritative.

Development continues on `main` in every component repository. `main` is never a release.

## Versions

| Version | Date | Content |
|---|---|---|
| v0.0.1 | 11 July 2026 | First public platform release: the existing robot (legacy: Raspberry Pi 5, Teensy 4.0 with the linorobot2 overlay, RPLIDAR A1). |
| v2.0.0-rc.1 | 26 November 2026 (candidate; planned 20 November, missed; not published until the owner's release decision) <!-- decision-allow: RELEASE-MILESTONES register keeps 20 Nov; owner chose RUNBOOK option B on 22 Nov 2026 --> | OpenAMRobot 2.0 Digital Twin release candidate: simulation only, one supported profile. Published as a GitHub pre-release. |
| v2.0.0 | 18 December 2026 (planned) | OpenAMRobot 2.0 final release, after physical integration, testing and acceptance. |

Note on v0.0.1 component tags: the `v0.0.1` tags in the component repositories were added on 6 October 2026, after the release. Each points to the commit recorded in the v0.0.1 `MANIFEST.json`, and the tagged content was verified byte-identical to the archive. In `openamr-platform-fw` the released commit is `2be927c`; its firmware is an overlay on `linorobot2_hardware` (branch `jazzy`, base `aaf9d59`, confirmation tracked in [openamr-platform-fw #13](https://github.com/openAMRobot/openamr-platform-fw/issues/13)).

---

# Included Repositories

- `openamr-platform-hw` — Hardware
- `openamr-platform-sw` — Software
- `openamr-platform-fw` — Firmware
- `openamrobot-ui` — User Interface
- `openamrobot-interfaces` — Shared Interfaces
- `openamrobot-comm` — Communication
- `openamrobot-docs` — Documentation
- `.github` — Governance & Community

---
## Why a Custom Release Archive?

OpenAMRobot is developed across multiple repositories covering hardware, software, firmware, the user interface, shared interfaces, communication, and documentation.

GitHub's automatically generated source archives contain only this release-builder repository. They do not contain the complete OpenAMRobot platform.

The official product-level release is therefore:

`OpenAMRobot-v0.0.1-source.zip` https://github.com/openAMRobot/openamrobot-release/releases/tag/v0.0.1

This archive combines the participating repositories into one frozen, versioned package for offline preservation, development, manufacturing, research, and education.

---

# Start Here

## 1. Read the Release Documentation

Before using the platform, read:

- `RELEASE_NOTES.md`
- `KNOWN_LIMITATIONS.md`

These documents describe the scope of this release, supported functionality, known issues, and current limitations.

---

## 2. Hardware

Open:

```
openamr-platform-hw/README.md
```

This repository contains:

- Bill of Materials (BOM)
- CAD models
- Manufacturing documentation
- Electrical documentation
- Wiring diagrams
- Assembly instructions
- Safety documentation

---

## 3. Firmware

Open:

```
openamr-platform-fw/README.md
```

This repository explains:

- Firmware architecture
- Flashing procedure
- micro-ROS integration
- Motor control
- Calibration
- Diagnostics

---

## 4. Software

Open:

```
openamr-platform-sw/README.md
```

Follow the software documentation to:

- Install ROS 2 Jazzy
- Build the workspace
- Launch Gazebo simulation
- Bring up the physical robot
- Configure Navigation
- Configure SLAM
- Test Auto Docking

---

## 5. User Interface

Open:

```
openamrobot-ui/README.md
```

This repository contains:

- Installation instructions
- UI architecture
- Blockly programming
- Navigation interface
- Diagnostics
- Camera streaming
- Voice / LLM interface

---

## 6. Documentation

Additional documentation is available in:

```
openamrobot-docs/
```

---

## 7. Verify the Release

Before using the release, verify:

- `VERSION`
- `MANIFEST.json`
- `checksums.sha256`

---

# Live Repositories

- Hardware: https://github.com/openAMRobot/openamr-platform-hw
- Software: https://github.com/openAMRobot/openamr-platform-sw
- Firmware: https://github.com/openAMRobot/openamr-platform-fw
- UI: https://github.com/openAMRobot/openamrobot-ui
- Interfaces: https://github.com/openAMRobot/openamrobot-interfaces
- Communication: https://github.com/openAMRobot/openamrobot-comm
- Documentation: https://github.com/openAMRobot/openamrobot-docs

---

# Demo Videos

- Mobile Robot Demo: https://youtu.be/i6PCJFTgUF8
- Release v0.0.1 Overview: https://www.youtube.com/shorts/LCLWUHWGkIY
- Wheel Assembly: https://youtu.be/FlsYwoiEAsk

---

# Support OpenAMRobot

If you find this project useful, please consider supporting its development.

- GitHub Sponsors: https://github.com/sponsors/openAMRobot

Your support helps us improve the hardware, firmware, software, documentation, educational materials, and future releases.

## Ownership, licensing, and contributions

OpenAMRobot is a project initiated, operated, and controlled by **Botshare LTD** (Cyprus Company ID HE479056). Botshare LTD owns the original OpenAMRobot material it created or that was assigned to it, and holds a permanent, sublicensable licence to contributions whose authors keep ownership. Third-party material remains subject to its respective ownership, licences, and notices.

Original OpenAMRobot software and firmware are licensed under MIT, documentation under CC BY 4.0, and hardware design source under CERN-OHL-P-2.0, as mapped in [`LICENSING.md`](LICENSING.md). Public distribution grants the permissions stated in the applicable licence; it does not transfer ownership of underlying copyright, trademarks, patents, or other intellectual property.

Accepted external contributions require DCO sign-off and an applicable Individual or Corporate Contributor Agreement. See the organization [IP Policy](https://github.com/openAMRobot/.github/blob/main/IP_POLICY.md), [Contribution Guide](https://github.com/openAMRobot/.github/blob/main/CONTRIBUTING.md), and [Contributor Agreement Process](https://github.com/openAMRobot/.github/blob/main/CLA.md).
