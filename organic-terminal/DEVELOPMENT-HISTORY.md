# OrganicOS and Organic Terminal — development history

**Baseline: December 14, 2026 | Active development**

This living record documents the development of OrganicOS and its Android-hosted development platform, Organic Terminal. Shane Collins leads the project direction, architecture, experimentation and release decisions, with AI-assisted development and contributions from upstream software communities.

Dates indicate recorded development discussions or milestones, not necessarily first invention, public release or production qualification. Earlier reported demonstrations are distinguished from recent build/test evidence. This is an initial history, not an exhaustive development log.

## March–November 2026 — foundations

| Date / period | Milestone or development direction | Status |
| --- | --- | --- |
| March 26 | Early OrganicOS terminal interface with system information and documentation links | Historical demonstration |
| March 30 | Splash screen and application launcher experimentation | Historical demonstration |
| May 10 | OrganicOS bridge and Linux-first development direction; Windows/WSL work temporarily deferred | Reported development |
| May 25 | Organic Terminal concept: unified Android terminal, native Android functions, SSH, session management and eventual desktop integration | Design milestone |
| June 11 | KDE-based desktop integration, native-style administration panel, networking/services/storage views and desktop theme experiments | Historical demonstrations |
| June 23 | OrganicOS image and documentation work; developer preview qualification criteria | Development |
| July 22 | Organic Bridge standalone Windows/WSL interoperability design | Design milestone |
| August 4 | Working WSL build reported; OrganicOS branding, GitHub organization and incremental component publication | Reported milestone |
| August | Input Nebula, Organic Glass, Organic Console and remote/cross-device integration development | Development |
| September | Android Translation Layer account-management and interoperability work | Reported development |
| November 29 | Local wake-word assistant research and initial wake-word demonstration | Reported milestone |

## December 2026 — accelerated development

| Date / period | Milestone or development direction | Status |
| --- | --- | --- |
| December 3–4 | Android control-layer expansion, Organic Terminal sessions, native Android access, wake-word connectivity and terminal interface work | Development and reported demonstrations |
| December 3–10 | Native terminal and SDK evolution: Android tooling, SSH, ADB, Shizuku, package management, build and signing workflows | Development; basic native terminal verified December 14 |
| December 6–10 | Input Nebula cross-device input and Organic Keyboard full-layout, controller and AI-assisted input features | Experimental; device qualification ongoing |
| December 7–10 | Organic Store development, biometric authorization research, signing infrastructure and game development | Development; individual features not fully qualified |
| December 8–14 | Jellyfish/Ephyra runtime research, workload lifecycle, service orchestration, storage and isolation experiments | Experimental; limited source preview published December 14 |
| December 9–10 | Local AI inference and NPU experiments, unified Nebula identity and Cortex orchestration research | Experimental |
| December 11 | Windows application execution research using Wine and related compatibility tooling | Prior reported Notepad/game demonstrations; not production-qualified |
| December 12–13 | Darwin/Mach-O research, including a simple interpreted Mach-O test | Experimental; no general macOS application compatibility claim |
| December 14 | Enderby Android execution backend for Moby: standalone build, signed artifact installed and verified; contract tests and image-verification research | Artifact and contract milestones; real workload qualification incomplete |
| December 14 | Organic Terminal candidate built and native PTY smoke tests passed; restrictive emulator removed from candidate | Verified development build, not installed or published |
| December 14 | Dependency, bootstrap, native-library, ADB, SDK and AI licensing inventory; separate public project documentation | Initial audit; distribution clearance pending |

## Supplemental development record — December 15, 2026

The following project areas and prior development activities are acknowledged as part of the November 28–December 14 development period. Dates are approximate recorded development periods, not claims of first invention or completed releases.

| Period | Project or development activity | Stage |
| --- | --- | --- |
| November 28–December 1 | Kokoro integration, Singing V11, Starlight Home and Organic voice/audio research | Reported experimental development |
| November 28–December 14 | Organic Glass, cross-platform interfaces and desktop integration | Development |
| November 29–December 3 | Organic AI Wake Core and custom wake-word research | Reported demonstrations and development |
| December 1 | Jupiter Nano local AI communication experiment | Historical reported demonstration |
| December 1–14 | Organic Android Control Layer, human-directed conversational engineering and device integration | Development; independent qualification ongoing |
| December 3–14 | Organic Engineering Core, engineering guides and development workflow | Development |
| December 4 onward | Codex Compositor and intelligent desktop interface research | Design concept |
| December 6–14 | Organic Sudo, native build tooling and service management | Development |
| December 7–14 | Organic Signing Vault and biometric authorization | Development and artifact verification; full qualification pending |
| December 7–14 | Organic Guardian security research and Organic Package Registry | Development |
| December 1–14 | Organic audio application portfolio, including Kokoro Console, Kokoro Speech, Vocal Studio, Singing Pair, Media Player, AutoPrompt and Notes | Installed application inventory recorded December 14; individual creation dates not established |
| December 7–14 | Organic Arcade and Nabu game development | Reported development |
| December 3–14 | Organic network integration and secure service hosting | Development |
| December 14 | NovaCore, Apollo, Input Nebula and Hermes integration review | Historical inspection report |
| December 14–15 | Organic Compliance and portfolio-wide licensing inventory | Initial audit; redistribution clearance pending |

This supplemental record is deliberately non-enabling: source code, technical mechanisms, private engineering records and unreleased designs remain withheld. It does not grant new software rights, assert patent priority, or claim that every feature is complete. Existing upstream licenses and lawful independent development remain unaffected.

## Visual development record

[View the twenty owner-selected development screenshots](gallery/README.md), published December 15, 2026, from the December 11–15 development period. These document experimental interfaces and demonstrations; implementation and private evidence remain withheld.

## Feature portfolio

- **Organic Terminal:** native shell workflows, sessions, terminal interface, Android integration, developer tools, package management, local execution and signing.
- **OrganicOS desktop and bridge:** Linux/KDE desktop research, administration, WSL interoperability, remote connectivity, theming and user experience.
- **Jellyfish / Ephyra:** native workload lifecycle, orchestration, isolation and recovery research.
- **Enderby:** experimental Android execution backend for Moby, with independent workload qualification still required.
- **Organic SDK:** local compilation and Android development environment; distribution scope and third-party rights under review.
- **Android Translation Layer and Android control integration:** interoperability, device capabilities, ADB, Shizuku and Binder research.
- **WATM / Darwin:** Windows compatibility and Mach-O execution research; no claim of general compatibility.
- **Nebula / Cortex / wake-word infrastructure:** assistant integration, local inference, NPU acceleration and intelligent orchestration research.
- **Input Nebula / Organic Keyboard:** cross-device control, full keyboard layouts, controller and input features.
- **Organic Store / Organic Package Registry:** software distribution, dependency planning, signing and compliance infrastructure.
- **Organic Arcade / Nabu:** original game and character development, game runtime experiments and asset licensing review.
- **Organic Glass:** desktop/interface and cross-device user experience research.

## Release boundaries

Only project descriptions, selected milestones, licensing policy and the already published Jellyfish source preview are public under this record. No new implementation, APK, SDK, model, game asset or private engineering evidence is distributed here.

The planned Organic Terminal Developer Preview will be separately scoped and reviewed. Unreleased independently owned and legally separable components are intended to remain proprietary by default, with separately negotiated commercial licensing where permissible. Applicable upstream terms and existing license grants remain intact. A private development label is not a new license and cannot restrict GPL-covered rights.

See [Development status](DEVELOPMENT-STATUS.md) and [Licensing](LICENSING.md).

## Private research acknowledgment and notice

**December 15, 2026 — Cortex JellyLink and hardware-accelerated AI research.**

OrganicOS records ongoing development of Cortex JellyLink, including research into on-device AI orchestration and NPU integration, led by Shane Collins with AI-assisted engineering. Implementation details, unpublished source, experimental designs and private engineering records are intentionally withheld.

We acknowledge Qualcomm, Microsoft, Google, Samsung, the Kokoro developers and the relevant upstream communities for the technologies supporting this research. Their respective intellectual property and license terms remain intact.

Please respect the boundaries of this independent development project. Do not access private systems or repositories without authorization, obtain or disclose confidential materials without permission, misrepresent authorship, or copy or commercially exploit protected unpublished work without the necessary rights. Please refrain from unauthorized interference with development. For legitimate collaboration or licensing inquiries, contact the project owner through this repository.

All rights in eligible independently owned unpublished material are reserved to their respective rights holders. Existing open-source permissions, lawful independent development and statutory rights are unaffected. This dated notice documents the project's development direction; it does not establish patent priority, assert infringement by any person, or disclose the implementation.

## Acknowledgments

A big thank you to **ChatGPT, Codex, and the entire OpenAI team** for their assistance throughout the OrganicOS development journey.

From brainstorming and architecture discussions to coding, debugging, research, testing, documentation and release planning, these tools have been valuable companions in turning ideas into working experiments. I am grateful to the people who build and maintain them.

I also thank the open-source developers and communities whose work has made this research possible, including the Termux, Android, Linux, KDE, Moby, and other upstream communities. Their contributions and applicable licenses deserve recognition and respect.

We also acknowledge **Google and Samsung** for their Android and on-device AI platform technologies. OrganicOS development makes use of Google AICore and ML Kit GenAI interfaces and investigates integration with Samsung's on-device AI services. Their respective platform software, models, SDKs and intellectual property remain subject to their own terms. Cortex, JellyLink and unreleased OrganicOS AI integration code remain in private development. This acknowledgment does not imply a partnership, endorsement or redistribution authorization.

— Shane Collins, OrganicOS project lead

This acknowledgment recognizes AI-assisted development and upstream contributions. It does not imply sponsorship, endorsement, partnership, certification, or ownership of the project by OpenAI or any upstream organization.
