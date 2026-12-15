# Organic Terminal

**A native Android engineering workspace | Active development**

Organic Terminal brings the tools of a developer workstation to an Android device: native shell access, multiple execution environments, local compilation, AI-assisted workflows and system integration. Developed by Shane Collins as part of OrganicOS, it builds on the Termux foundation and extends it through original integration and runtime work.

## Engineering accomplishments

- **Native ARM64 development:** a working shell, local toolchains, Android SDK integration, package management and signing workflows.
- **Jellyfish Native Engine:** Shane Collins's Android-native half-container architecture. Jellyfish separates workload execution and state while designing for controlled communication with the surrounding system, services and hardware. Its isolation is a demonstrated accomplishment: native workers ran under distinct Android identities with enforced access boundaries, independent state and checkpoint recovery. Two Redis 8.12.2 workloads also ran concurrently through the Docker CLI, retained separate database contents and recovered state after restart. Jellyfish's purpose is to combine independence with integration, rather than reproduce a conventional container architecture.
- **WATM:** Windows compatibility research using Wine and related tools. Running familiar applications and games on Android provided tangible milestones while developing and debugging the execution and presentation environment.
- **Enderby:** a separate Android execution backend for Moby, with an ARM64 build, image integrity checks, and passing parser/session and Moby contract tests.
- **Organic Darwin:** an ARM64 command-line environment and a restricted Mach-O interpreter experiment.
- **Nebula and Organic Keyboard:** local AI-assisted workflows, input integration and controller interfaces.
- **Android integration:** Shizuku-authorized shell access, device tools, floating terminal windows and a unified session selector.

[See the development gallery](gallery/README.md) · [Explore the project history](DEVELOPMENT-HISTORY.md) · [Read the technical milestones](DEVELOPMENT-STATUS.md)

**[Jellyfish's historical development](JELLYFISH-HISTORY.md)** traces its half-container principles through earlier Apollo, Plasma and Moonlight Nebula engineering on NovaCore, including Qt 5/Qt 6 compatibility and dedicated dependency environments.

The wider OrganicOS speech work also has its own dated [Kokoro, Orca and Kokoro Say development history](KOKORO-HISTORY.md), documenting shared speech capabilities across desktop interfaces.

[Independent services and Organic Glass integration](SERVICE-INTEGRATION-HISTORY.md) documents Home Assistant, Open WebUI and Jellyfin as further examples of the wider OrganicOS architecture.

The [Organic Glass and wallpaper history](GLASS-WALLPAPER-HISTORY.md) records the earlier desktop application host, independently launched visual environments and assistant integration that inform the wider OrganicOS workspace.

[Parallax Computing](PARALLAX-COMPUTING.md) connects Organic Terminal and Jellyfish to the wider architectural vision. The [heterogeneous computing history](HETEROGENEOUS-COMPUTING-HISTORY.md) documents earlier cross-architecture, GPU and connected Android node research.

## Why build this?

A phone can be more than a consumer device. Organic Terminal explores what becomes possible when a mobile device becomes an engineering workstation, a local AI environment and a platform for experimenting with new execution architectures.

The work has involved repeated testing, debugging, design revisions and problem-solving, with Shane directing the engineering decisions and AI assisting with implementation. Thank you to the developers of Termux, Android, Wine, Moby, Shizuku and the many other technologies that help make this journey possible.

## Developer preview

The first public preview is being prepared as a selected portion of the wider environment. Working development milestones and release readiness are tracked separately. See [development status](DEVELOPMENT-STATUS.md) and [licensing and distribution](LICENSING.md) for details.
