# OrganicOS and Organic Terminal — development history

**Development record | December 15, 2026**

OrganicOS began with a vision of a computing environment that brings devices, operating systems, AI and human creativity together. Shane Collins leads its architecture, integration, experimentation and development decisions, with ChatGPT and Codex assisting with research, coding, debugging and testing.

This timeline celebrates the work of turning ideas into functioning technology: the experiments, discoveries, stubborn bugs, redesigns and milestones that make an independent engineering project possible. Dates reflect recorded development activity and demonstrations.

[Explore the visual development gallery](gallery/README.md)

## January 2025 — Organic Quantum AI OS

The [original concept archive](../docs/history/organic-quantum-ai-os/README.md) preserves three papers internally dated January 29–30, 2025. The founder recalls developing the concept while working as an over-the-road truck driver, before the NovaCore headless AI installation. This is the conceptual origin; the later engineering timeline records implementation. The Omarchy Experiment is a subsequent expansion of earlier Windows/Linux work, not its origin.

## Parallax Computing — consolidated architectural review

The December 15 review connects NovaCore's independent runtime and desktop integrations with Organic OS's September heterogeneous compute and Android interoperability research. The [Parallax Computing overview](PARALLAX-COMPUTING.md) defines the proposed architecture and its engineering foundations. The [heterogeneous computing history](HETEROGENEOUS-COMPUTING-HISTORY.md) preserves dated measurements, cross-device proofs, Vulkan storage experiments and the rooted Android node verification.

## Cockpit, Nebula and application integration

The [Cockpit and Nebula engineering history](COCKPIT-NEBULA-HISTORY.md) records July–December 2026 portal development, the September system-management and AI workspace, application compatibility work, the December Organic Nexus gateway and live local service verification. NovaCore's further desktop/settings modules and Windows-side history remain separate audit chapters.

## Bidirectional presentation across Linux and Android

See [the dated streaming and capture record](BIDIRECTIONAL-PRESENTATION-HISTORY.md) for September 2026 Apollo/Moonlight wallpaper, separate Onn desktop sessions and the Nebula Mirror capture/control architecture, including December 15 live capture verification.

## Organic Glass and independent visual environments

The March 21 Organic Glass Git baseline, March wallpaper MCP server, April assistant bridge commits and subsequent application-wallpaper milestones establish a recurring design approach: independently managed applications and services presented within a coordinated desktop. Later VM wallpaper and terminal graphics work extends the approach to additional execution surfaces. [Explore the dated Organic Glass and wallpaper engineering history](GLASS-WALLPAPER-HISTORY.md).

## Independent services and desktop integration

NovaCore's surviving Open WebUI, Jellyfin and Home Assistant service records date to September, November and December 2025 respectively. June 2026 Organic Glass desktop applications and Nebula compatibility bridges extend these independent service environments into a coordinated operating experience. [Read the dated service integration history](SERVICE-INTEGRATION-HISTORY.md).

## Wyoming voice pipeline and custom wake words

March–April 2026 records establish independent Whisper, openWakeWord and Kokoro speech integration through Wyoming and Home Assistant, including the custom Nebula wake-word model. [Read the dated Wyoming development record](WYOMING-HISTORY.md).

## Kokoro — speech as an operating-system capability

January 2026 records show Kokoro Say and Speech Dispatcher integration on NovaCore. May development snapshots document Orca voice selection, global text reading, Speak Out Loud, KDE accessibility, browser and Plasma integration. The live speech backend was verified again on December 15. [Explore the dated Kokoro and Orca engineering history](KOKORO-HISTORY.md).

## Jellyfish's earlier Linux foundations

The half-container architecture grew out of recurring OrganicOS compatibility and integration work. Surviving NovaCore records include version-specific dependency trees dated October 2025 and February 2026, an April 29 Apollo service-boundary design, June 8 custom Qt dependencies, June 16 Plasma/Moonlight application integration and a July 14 working Apollo GPU-capture snapshot. These provide historical context for the Android-native Jellyfish milestones in December.

[Read the dated Jellyfish engineering history](JELLYFISH-HISTORY.md), including the distinction between earlier dependency separation and the later demonstrated Android worker isolation.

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
| December 6–10 | Input Nebula cross-device input and Organic Keyboard full-layout, controller and AI-assisted input features | Full-layout keyboard, controller and cross-device input development |
| December 7–10 | Organic Store development, biometric authorization research, signing infrastructure and game development | Store, signing, biometrics and game development milestones |
| December 8–14 | Jellyfish/Ephyra half-container architecture, native execution, workload lifecycle, isolation and recovery | OS-enforced worker isolation, concurrent Redis workloads, independent state and recovery demonstrated; source preview published December 14 |
| December 9–10 | Local AI inference and NPU experiments, unified Nebula identity and Cortex orchestration research | On-device inference and orchestration development |
| December 11 | Windows application execution research using Wine and related compatibility tooling | Notepad and game compatibility demonstrations |
| December 12–13 | Darwin/Mach-O research, including a simple interpreted Mach-O test | Restricted Mach-O interpretation demonstrated |
| December 14 | Enderby Android execution backend for Moby: standalone build, signed artifact installed and verified; contract tests and image-verification research | ARM64 build, image verification and 29 contract tests |
| December 14 | Organic Terminal candidate built and native PTY smoke tests passed; restrictive emulator removed from candidate | Development build and native PTY tests passed |
| December 14 | Dependency, bootstrap, native-library, ADB, SDK and AI licensing inventory; separate public project documentation | Component inventory and release planning |

## Supplemental development record — December 15, 2026

The following project areas and prior development activities are acknowledged as part of the November 28–December 14 development period. Dates are approximate recorded development periods, not claims of first invention or completed releases.

| Period | Project or development activity | Stage |
| --- | --- | --- |
| November 28–December 1 | Kokoro integration, Singing V11, Starlight Home and Organic voice/audio research | Voice and audio research milestones |
| November 28–December 14 | Organic Glass, cross-platform interfaces and desktop integration | Development |
| November 29–December 3 | Organic AI Wake Core and custom wake-word research | Reported demonstrations and development |
| December 1 | Jupiter Nano local AI communication experiment | Historical reported demonstration |
| December 1–14 | Organic Android Control Layer, human-directed conversational engineering and device integration | Conversational device integration and engineering workflows |
| December 3–14 | Organic Engineering Core, engineering guides and development workflow | Development |
| December 4 onward | Codex Compositor and intelligent desktop interface research | Design concept |
| December 6–14 | Organic Sudo, native build tooling and service management | Development |
| December 7–14 | Organic Signing Vault and biometric authorization | Signing and biometric authorization development; artifact verification |
| December 7–14 | Organic Guardian security research and Organic Package Registry | Development |
| December 1–14 | Organic audio application portfolio, including Kokoro Console, Kokoro Speech, Vocal Studio, Singing Pair, Media Player, AutoPrompt and Notes | Installed application portfolio recorded December 14 |
| December 7–14 | Organic Arcade and Nabu game development | Reported development |
| December 3–14 | Organic network integration and secure service hosting | Development |
| December 14 | NovaCore, Apollo, Input Nebula and Hermes integration review | Historical inspection report |
| December 14–15 | Organic Compliance and portfolio-wide licensing inventory | Portfolio inventory and release planning |

These milestones reflect a broad portfolio of interconnected development work. Unpublished implementations remain private; the public gallery celebrates the results and the people behind them.

## Visual development record

[View the twenty owner-selected development screenshots](gallery/README.md), published December 15, 2026, from the December 11–15 development period. These show the progression of native execution, application compatibility, AI, speech and mobile interfaces.

## Feature portfolio

- **Organic Terminal:** native shell workflows, sessions, terminal interface, Android integration, developer tools, package management, local execution and signing.
- **OrganicOS desktop and bridge:** Linux/KDE desktop research, administration, WSL interoperability, remote connectivity, theming and user experience.
- **Jellyfish / Ephyra:** Shane's native Android half-container architecture, developed to isolate workload execution and state while enabling deliberately managed integration with the surrounding computing environment. Device tests demonstrated OS-enforced worker boundaries, lifecycle independence and checkpoint recovery. Concurrent Redis 8.12.2 workloads were created, started and managed through the Docker CLI, with separate database contents and successful restart recovery. This is a distinct execution architecture with its own design goals.
- **Enderby:** Android execution backend for Moby development, with ARM64 build, content integrity validation and passing contract tests.
- **Organic SDK:** local compilation and an Android development environment that supports building applications on the device.
- **Android Translation Layer and Android control integration:** interoperability, device capabilities, ADB, Shizuku and Binder research.
- **WATM / Darwin:** Windows application execution and presentation integration, plus restricted Mach-O execution research.
- **Nebula / Cortex / wake-word infrastructure:** assistant integration, local inference, NPU acceleration and intelligent orchestration research.
- **Input Nebula / Organic Keyboard:** cross-device control, full keyboard layouts, controller and input features.
- **Organic Store / Organic Package Registry:** software distribution, dependency planning, signing and compliance infrastructure.
- **Organic Arcade / Nabu:** original game and character development and game runtime experiments.
- **Organic Glass:** desktop/interface and cross-device user experience research.

## Cortex JellyLink and hardware-accelerated AI

Cortex JellyLink is Shane's ongoing research into how local AI and independently managed execution components can cooperate within OrganicOS. This work includes on-device inference, NPU integration and intelligent workload orchestration. The engineering challenge is to make these capabilities work together as a coherent system rather than as disconnected tools.

Thank you to Qualcomm, Microsoft, Google, Samsung, Kokoro and the upstream communities for the platform technologies that support this work. Shane's independently developed orchestration and integration work remains in private development.

For public preview scope, licensing and protection of unpublished work, see [Development status](DEVELOPMENT-STATUS.md) and [Licensing](LICENSING.md).

## Acknowledgments

A big thank you to **ChatGPT, Codex, and the entire OpenAI team** for their assistance throughout the OrganicOS development journey.

From brainstorming and architecture discussions to coding, debugging, research, testing, documentation and release planning, these tools have been valuable companions in turning ideas into working experiments. I am grateful to the people who build and maintain them.

I also thank the open-source developers and communities whose work has made this research possible, including the Termux, Android, Linux, KDE, Moby, and other upstream communities. Their contributions and applicable licenses deserve recognition and respect.

A special thank you to **Google and Samsung** for the Android and on-device AI technologies that have opened new possibilities for independent developers. OrganicOS has explored Google AICore and ML Kit GenAI integration and Samsung's on-device AI ecosystem. These technologies are important building blocks; the work of designing the OrganicOS architecture, integrating its components, debugging their interactions and shaping the user experience has been an ongoing engineering effort directed by Shane. The platform developers deserve credit for their technology, and the OrganicOS project deserves credit for its own integration and original development.

— Shane Collins, OrganicOS project lead

These acknowledgments express gratitude to the people whose work has helped make this independent project possible. See [Licensing](LICENSING.md) for the respective software rights and release terms.
