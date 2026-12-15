# Parallax Computing — the OrganicOS architectural vision

**Shane Collins · Independent engineering · Development review, December 15, 2026**

## A computing environment is greater than any one of its components

Parallax Computing is my proposed architecture for independently managed computing environments that cooperate as a unified system. Rather than forcing every application, dependency, processor and operating environment into one execution context, it treats their differences as opportunities for integration.

The central idea is to preserve independence where it matters and establish cooperation where it creates useful capability. A desktop may present an application that executes elsewhere; a processor may perform one stage of a workload while a different processor completes another; an Android device may provide a real framework service or hardware capability to a Linux application. These are related engineering problems, approached through explicit boundaries and communication contracts.

OrganicOS is the practical development platform for this vision. Its historical record now spans multiple computers, Android phones, television devices, native services, graphical environments and AI engines.

## Conceptual origins — January 2025

The [Organic Quantum AI OS archive](../docs/history/organic-quantum-ai-os/README.md) preserves the original January 2025 AI-integrated operating-system proposals. Shane recalls developing the vision on the road before the NovaCore server existed. NovaCore and Windows/Linux interoperability experiments were later practical steps; the September 2026 Omarchy Experiment extended those ideas. The early speculative multi-state hardware and biometric proposals are not equivalent to the later Parallax Computing architecture or demonstrated implementations.

## The architectural vocabulary

| Concept | Role |
| --- | --- |
| **Parallax Computing** | The proposed overarching architecture for cooperating execution environments, presentation surfaces and computing resources. |
| **Dual Binary Architecture** | The proposed foundational model of two independently functioning software environments participating in one coordinated system. Its exact execution and boot contract is still under development. |
| **Heterogeneous cooperative computing** | The established technical field of heterogeneous computing, applied here to workloads that cross processor, GPU, instruction-set and device boundaries. |
| **Jellyfish** | The OrganicOS half-container architecture: retain specialized execution boundaries and integrate selected capabilities through controlled interfaces. |
| **Ephyra / Enderby** | Android-native execution research: Jellyfish's Ephyra engine and the separately developed Enderby Moby backend. |
| **Organic Glass** | Application host, visual integration and independent presentation environments. |
| **ATL** | Android Translation Layer integration, local application presentation and selected real Android service bridges. |
| **Nebula / Cortex / Nexus** | AI, modular cognitive execution and distributed service integration research. |

Heterogeneous computing, virtualization, compatibility layers, distributed systems and shared-memory pipelines are established fields. Parallax Computing is the OrganicOS project's proposed synthesis and design direction, not a claim to have invented those underlying technologies.

## Five architectural principles

1. **Independent execution:** retain each component's required runtime, dependencies, identity and state.
2. **Cooperative capability extension:** use a defined adapter, translation mechanism or remote service when a component lacks a required capability.
3. **Heterogeneous workload cooperation:** divide computation according to the strengths and constraints of available CPU, GPU, NPU and remote-device resources.
4. **Independent presentation:** let an application or guest environment present its output within a larger desktop without requiring identical graphical or software dependencies.
5. **Controlled integration and continuity:** define resource ownership, authorization, synchronization, lifecycle and recovery at the boundaries. Preserve the ability to stop or replace a component without unnecessarily disrupting its peers.

## From historical experiments to the current engineering foundation

| Area | Demonstrated or recorded engineering |
| --- | --- |
| Linux compatibility | Separate Qt 5 and Qt 6 environments; dedicated application display surfaces; Apollo GPU capture and streaming. |
| Native services | Independent Home Assistant, Open WebUI and Jellyfin services dating to 2025; Organic Glass desktop integration and compatibility bridges. |
| Voice and accessibility | Kokoro Say, Orca/Speech Dispatcher, desktop reading, Wyoming speech pipeline, faster-whisper and custom Nebula wake-word model. |
| Desktop application environments | Organic Glass panels, independent HUD, wallpaper MCP tools, application wallpaper, Moonlight, VM launchers and terminal graphics. |
| Binary interoperability | Recorded ARM32 and ARM64 workers executing under QEMU on x86-64 and requesting a real Android framework service. |
| Device form factors | Rooted Android TV node, ARM64 Alpine userspace artifacts, mounted PC-backed storage; separately recorded native ARM64 work on an Onn Pro node. |
| Heterogeneous compute | Intel HD 2500 OpenCL computation, K620 speech inference, Intel-to-NVIDIA shared-RAM pipeline, simultaneous neural-network branches, Vulkan packed-storage and remote Mali experiments. |
| Android workload boundaries | Jellyfish's fixed-profile Android OS-enforced worker isolation, concurrent Redis instances, independent state and checkpoint recovery. |
| Android-hosted compatibility | Organic Terminal, WATM Windows application experiments, restricted Darwin Mach-O interpreter and Enderby Moby contract research. |

The detailed measurements, dates and limits of the newly reviewed Organic OS machine are collected in [Heterogeneous computing and cross-device engineering](HETEROGENEOUS-COMPUTING-HISTORY.md).

## System-management and intelligence integration

The [Cockpit, Nebula and application ecosystem](COCKPIT-NEBULA-HISTORY.md) chapter adds the management and coordination layer: customized Cockpit packages, a backend registry and revision-checked notebooks, Star Atlas, a common agent frontend, local inference and speech services, the Organic Nexus context gateway and the local OrganicOS portal. These are complementary pieces of the architectural vision, with their own documented implementation and verification boundaries.

The [bidirectional presentation history](BIDIRECTIONAL-PRESENTATION-HISTORY.md) documents both Linux-to-Android wallpaper streaming and the reverse physical Android-to-Linux wallpaper path, including independent input and live capture verification.

## The next architectural step

The proposed Dual Binary Architecture would bring the independent application and presentation environments together into a more unified operating model. The direction is to consolidate the separate wallpaper plugins into a coordinated environment and develop a well-defined relationship between independently functioning software execution contexts.

The specification should address binary/ABI compatibility, process and state ownership, display and input routing, resource arbitration, failure containment, identity, authorization and recovery. It must establish which components can execute independently, what resources they may share, and how the system behaves when one environment stops.

Existing prototypes provide practical evidence for parts of this direction. A complete dual-binary system with independently bootable environments, general workload compatibility and automatic failover is not asserted as a completed implementation.

## Engineering history and supporting evidence

- [Jellyfish — the evolution of the half-container](JELLYFISH-HISTORY.md)
- [Kokoro speech and accessibility integration](KOKORO-HISTORY.md)
- [Home Assistant, Open WebUI and Jellyfin](SERVICE-INTEGRATION-HISTORY.md)
- [Wyoming and Nebula wake-word engineering](WYOMING-HISTORY.md)
- [Organic Glass and executable wallpaper environments](GLASS-WALLPAPER-HISTORY.md)
- [Heterogeneous computing and cross-device engineering](HETEROGENEOUS-COMPUTING-HISTORY.md)
- [Full development timeline](DEVELOPMENT-HISTORY.md)
- [Visual development gallery](gallery/README.md)
- [Organic Terminal](README.md)

The December 15 review inspected NovaCore, the separate Organic OS Linux workstation and its attached Android TV node. The Windows 11 workstation remains a future review chapter. Historical test records and current read-only observations are distinguished throughout.

I lead the architecture, integration, testing and design of OrganicOS with help from ChatGPT, Codex and open-source contributors. The work builds on Linux, Android, Qt, KDE, Mesa, QEMU, CUDA, OpenCL, Vulkan, the upstream application and speech projects, and many other technologies. Their contributions are essential to the project.

**Two environments need not become identical to work as one. Their independence can be the foundation of their cooperation.**

[OrganicOS home](../README.md)
