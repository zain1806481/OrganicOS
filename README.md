# OrganicOS

OrganicOS is a Linux distribution and complete operating-system project. It combines a Linux base, an OrganicOS desktop experience, system services, hardware integration, and local AI tools into one coherent operating environment.

Public website: [organic-os.org](https://organic-os.org/)


## Original vision — January 2025

**[Organic Quantum AI OS — the original concept archive](docs/history/organic-quantum-ai-os/README.md)** preserves three recovered January 29–30, 2025 concept documents from Shane Collins's trucking years, before NovaCore and the Omarchy Experiment. The archive distinguishes the original speculative proposals from later demonstrated engineering.

## From ideas to working technology

OrganicOS is an independent engineering project led by Shane Collins. I am building a connected computing environment where Linux, Android, desktop applications, local AI and development tools work together. My aim is to inspire people to experiment, learn and build something of their own, using the resources they have.

I direct the architecture, integration, testing and iteration with help from ChatGPT, Codex and the open-source community. The challenge is not simply assembling existing programs: it is finding ways to make them work together, solving the problems encountered along the way, and turning ideas into useful technology.

### Parallax Computing and heterogeneous execution

**[Parallax Computing — architectural vision and engineering foundations](organic-terminal/PARALLAX-COMPUTING.md)** — a unified overview of Dual Binary Architecture, Jellyfish, Organic Glass, ATL, independent speech and application environments, and cooperative computing across processors and devices.

**[Heterogeneous computing and cross-device engineering](organic-terminal/HETEROGENEOUS-COMPUTING-HISTORY.md)** — September–December 2026 evidence of Intel/NVIDIA GPU cooperation, shared-memory pipelines, Vulkan capability extension, ARM32/ARM64 execution, Android service bridges and a rooted Android TV computing node.

**[Cockpit, Nebula and the application ecosystem](organic-terminal/COCKPIT-NEBULA-HISTORY.md)** — custom system-management overlays, AI registry and notebooks, agent gateway, Star Atlas, local voice, Organic Nexus and the OrganicOS portal; includes December 15 local service verification.

**[Bidirectional desktop presentation and Android wallpaper integration](organic-terminal/BIDIRECTIONAL-PRESENTATION-HISTORY.md)** — Apollo/Moonlight desktop streaming to Android, independent Onn sessions, and physical Android HDMI capture into the Omarchy background with a separate scrcpy control window.

### Speech and accessibility engineering

**[Kokoro, Orca and Kokoro Say — development history](organic-terminal/KOKORO-HISTORY.md)** — from January 2026 speech integration to global reading, voice selection, desktop accessibility, browser and Plasma interfaces, and live speech-service verification.

**[Home Assistant, Open WebUI and Jellyfin — integration history](organic-terminal/SERVICE-INTEGRATION-HISTORY.md)** — independent native service environments, Organic Glass desktop interfaces and custom compatibility bridges, with records dating to September 2025.

**[Wyoming and Nebula voice pipeline](organic-terminal/WYOMING-HISTORY.md)** — dated wake-word, Whisper and Kokoro integration records, including custom Nebula model development and live Wyoming protocol verification.

**[Organic Glass and executable wallpaper environments](organic-terminal/GLASS-WALLPAPER-HISTORY.md)** — March–November 2026 records of the application host, assistant bridges, independently launched visual environments, streaming and guest operating-system presentation.

### December 2026 — engineering highlights

| Project | What has been accomplished |
| --- | --- |
| Organic Terminal | Native ARM64 Android shell, multisession workspace, local compilation, SDK and Android integration. |
| Jellyfish Native Engine | Android-native half-container architecture with demonstrated OS-enforced worker isolation, concurrent Redis execution, independent state and checkpoint recovery; designed for controlled integration with host services and hardware. |
| WATM | Android-hosted Windows application compatibility; Notepad, Space Cadet Pinball and Cave Story used to explore and test the evolving execution environment. |
| Enderby | Separate native Android execution backend for Moby; ARM64 build, image integrity verification and 29 parser/session and Moby contract tests. |
| Organic Darwin | ARM64 shell and a working restricted Mach-O interpreter experiment. |
| Nebula, Cortex JellyLink and Kokoro | Local model inference, AI orchestration research and on-device speech integration. |
| Organic Glass and Organic Keyboard | Layered application workspace, controller and keyboard interfaces, and integrated AI tools. |

**[Explore the 20-image development gallery](organic-terminal/gallery/README.md)** · **[Read the development timeline](organic-terminal/DEVELOPMENT-HISTORY.md)** · **[Organic Terminal and its engineering milestones](organic-terminal/README.md)**

**[Jellyfish: the evolution of the half-container](organic-terminal/JELLYFISH-HISTORY.md)** — dated engineering evidence from NovaCore's earlier Linux dependency and service separation work through December's demonstrated Android isolation and concurrent Redis execution.

<table>
  <tr>
    <td align="center"><a href="organic-terminal/gallery/02-jellyfish-core.jpg"><img src="organic-terminal/gallery/02-jellyfish-core.jpg" width="185" alt="Jellyfish Native Engine"></a><br>Jellyfish</td>
    <td align="center"><a href="organic-terminal/gallery/01-watm-runtime.jpg"><img src="organic-terminal/gallery/01-watm-runtime.jpg" width="185" alt="WATM runtime"></a><br>WATM</td>
    <td align="center"><a href="organic-terminal/gallery/14-native-terminal.jpg"><img src="organic-terminal/gallery/14-native-terminal.jpg" width="185" alt="Native ARM64 terminal"></a><br>Organic Terminal</td>
    <td align="center"><a href="organic-terminal/gallery/10-nebula-keyboard.jpg"><img src="organic-terminal/gallery/10-nebula-keyboard.jpg" width="185" alt="Nebula AI keyboard integration"></a><br>Nebula AI</td>
  </tr>
</table>

These milestones are part of a continuing engineering journey. Some implementations are in private development; [development status](organic-terminal/DEVELOPMENT-STATUS.md) and [licensing](organic-terminal/LICENSING.md) explain the scope of the public preview.

This repository is the public coordination and release home for OrganicOS. It defines the system architecture, tracks the source components, and will hold reproducible packaging and installation workflows. The running system and desktop components are being consolidated from the related OrganicOS source projects; this repository does not yet contain a complete installable distribution image.

## What OrganicOS is

- A complete Linux operating system project, not a browser plugin or add-on.
- A desktop environment and system integration layer built on Linux and KDE technologies.
- A home for local-first AI, voice, device, streaming, and desktop services that are integrated into the operating system.
- An open-source operating-system project whose source, packaging, and documentation are being consolidated around the OrganicOS name.

## Executive summary

OrganicOS is an open source operating system and integrated computing ecosystem
that unifies AI, desktop computing, remote systems, development tools,
automation, virtualization, media services, and cross-device workflows. It is
not another standalone application or AI plugin. It combines proven open source
technologies with original components into a cohesive operating system.

The project is not defined by one feature. Its purpose is to make the pieces
work together: local computing, cloud services, remote systems, AI, media,
automation, development, and open source software in one transparent,
extensible, community-driven platform.

Read the full [OrganicOS Executive Summary](docs/EXECUTIVE_SUMMARY.md).

## What this project is trying to build

OrganicOS is a cross-platform operating environment. The goal is not simply to
install another desktop on one computer. The goal is to make one OrganicOS
system usable across a native Linux host, a Windows workstation, remote
displays, connected devices, and a WSL2 bridge while keeping system services,
desktop integrations, AI tools, and device paths coordinated.

The native system is Linux. Windows is a display, workstation, and integration
endpoint. WSL2 is an additional Linux runtime and bridge on Windows. These
roles are connected, but they are not interchangeable: the headless Linux
machine is the native OrganicOS host, while Windows and WSL2 extend how that
host is viewed and used.

## Actual runtime arrangement

OrganicOS runs on a headless Linux server. The operating system starts a KDE
Plasma desktop session on X11. A customized Plasma wallpaper application,
derived from Sebastian Krzyszkowiak's upstream application substrate, provides
the Wayland-capable wallpaper backend.

Moonlight Nebula runs inside that wallpaper surface and presents the Windows
desktop stream. Apollo Nebula and Supernova provide the Linux/KDE integration,
capture, streaming, and handoff infrastructure around the path. The result is
a hybrid X11/Wayland display system: Linux and Plasma remain the host, while
the Windows desktop is rendered through the wallpaper stream.

`headless Linux server -> Plasma/X11 -> wallpaper application -> Wayland
wallpaper surface -> Moonlight Nebula -> Windows desktop`

The Windows side is also part of this operating model. A custom Moonlight
Nebula fork receives the Linux desktop stream through the Windows extended
monitor, while the custom Apollo Nebula/Supernova path performs GPU capture and
streaming from the headless unit. A bridge layer connects the native system to
the working OrganicOS WSL2 environment, so OrganicOS can also run as a WSL2
Linux environment on Windows. WSL2 is a bridge and development/runtime target;
it does not replace the native headless Linux operating system.

Organic Glass is an OrganicOS application shim and integration surface used to
build and host other OrganicOS applications. It is not the Plasma desktop, not
the Windows desktop, not Apollo Nebula itself, and not the operating system by
itself.

## How the cross-platform system works

### 1. Native OrganicOS host

The headless unit boots Linux and runs the OrganicOS services, drivers, GPU
capture path, system integrations, and KDE Plasma session. Plasma is the real
desktop environment. The current session is X11, so the desktop shell,
windows, panels, System Settings modules, and widgets run on that X11 session.

### 2. Hybrid wallpaper display

The customized Plasma wallpaper application is a display substrate, not a
second desktop environment. It creates the Wayland-capable wallpaper surface
inside the X11 Plasma desktop. X11 remains the host desktop protocol while a
Wayland socket provides the backend surface for the wallpaper application.

### 3. OrganicOS through Moonlight Nebula

Moonlight Nebula is integrated into that wallpaper surface. The stream is
rendered as part of the desktop background, so the OrganicOS environment can
carry a live remote desktop surface instead of treating streaming as a
separate application window. The animated wallpaper, Plasma shell, normal
Linux windows, terminal, and streamed desktop are visible parts of one
operating environment.

### 4. GPU capture and Windows endpoint

The custom Apollo Nebula and Supernova path captures the Linux display from the
headless unit using GPU capture, performs the host and streaming work, and
hands the stream to the custom Moonlight Nebula client on Windows. Windows
shows the result through an extended monitor. The Windows desktop is the
workstation view into the headless OrganicOS system, while the Linux machine
remains the system running the operating environment.

### 5. WSL2 bridge

OrganicOS also has a working WSL2 environment. WSL2 provides a Linux runtime
and bridge layer inside Windows for development, tooling, and Windows-side
integration. It is part of the cross-platform design, but it is not a
replacement for the native headless installation or a claim that the complete
distribution image is finished.

The complete relationship is:

```text
headless Linux unit
  -> OrganicOS services and GPU capture
  -> KDE Plasma on X11
  -> customized Plasma wallpaper application
  -> Wayland-capable wallpaper surface
  -> Moonlight Nebula integration
  -> Windows extended-monitor view
  -> OrganicOS WSL2 bridge and Windows-side tooling
```

This architecture crosses operating-system services, KDE Plasma, X11,
Wayland, GPU capture, remote display, Windows integration, WSL2, device
control, and application shims. OrganicOS is being developed as a coordinated
operating system and cross-platform runtime, not as a plugin that can be
copied into a single application folder.

## Current status

OrganicOS is under active development on Linux. The public repository is currently the integration and release boundary while hardware enablement, desktop integration, system services, packaging, and installation workflows are consolidated from the related source trees.

The project should not be described as a finished distribution release until a reproducible build, installer or image, package set, and installation documentation are published.

## Project history

Early research notes about organic computing, AI-assisted firmware, multi-state
processing, and human-device integration remain available in
[`docs/archive/legacy-concepts/`](docs/archive/legacy-concepts/). They provide
historical context; this repository uses OrganicOS as the current project and
operating-system name.

## Documentation

- [Project status](docs/PROJECT_STATUS.md) - current scope, implementation boundaries, and release criteria.
- [System architecture](docs/SYSTEM_ARCHITECTURE.md) - the operating-system layers and ownership boundaries.
- [How OrganicOS works](docs/HOW_ORGANICOS_WORKS.md) - the Linux, KDE, Organic Glass, streaming, and device paths.
- [Module catalog](docs/MODULE_CATALOG.md) - the verified Organic Glass, Apollo Nebula, Moonlight Nebula, KDE, wallpaper, voice, and device modules.
- [Input Nebula integration](docs/INPUT_NEBULA_INTEGRATION.md) - the operating-system subsystem boundary and deferred release gate.
- [Project overview](docs/PROJECT_OVERVIEW.md) - the public scope and system identity.
- [Acknowledgments](ACKNOWLEDGMENTS.md) - upstream projects, forks, authors, and attribution boundaries.
- [Third-party notices](THIRD_PARTY_NOTICES.md) - license placement and release audit status.
- [Historical design notes](docs/) - preserved research and proposal material.

## Visuals

Public screenshots and identity assets are available in [`assets/`](assets/), including the OrganicOS boot identity, Organic Glass, KDE shell, and Input Nebula surfaces.

## Contributing

Contributions to the Linux system, desktop integration, hardware support, packaging, documentation, and local AI services are welcome. Please open an issue describing the proposed change before beginning work that affects system architecture or distribution packaging.

## License

OrganicOS-owned material is released under the MIT License. See [LICENSE](LICENSE).
Upstream and fork-derived components retain their own licenses and notices; see
the [acknowledgments](ACKNOWLEDGMENTS.md) and [third-party notices](THIRD_PARTY_NOTICES.md)
before redistributing a build.
