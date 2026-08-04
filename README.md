# OrganicOS

OrganicOS is a Linux distribution and complete operating-system project. It combines a Linux base, an OrganicOS desktop experience, system services, hardware integration, and local AI tools into one coherent operating environment.

Public website: [organic-os.org](https://organic-os.org/)

This repository is the public coordination and release home for OrganicOS. It defines the system architecture, tracks the source components, and will hold reproducible packaging and installation workflows. The running system and desktop components are being consolidated from the related OrganicOS source projects; this repository does not yet contain a complete installable distribution image.

## What OrganicOS is

- A complete Linux operating system project, not a browser plugin or add-on.
- A desktop environment and system integration layer built on Linux and KDE technologies.
- A home for local-first AI, voice, device, streaming, and desktop services that are integrated into the operating system.
- An open-source operating-system project whose source, packaging, and documentation are being consolidated around the OrganicOS name.


## Actual runtime arrangement

OrganicOS runs on a headless Linux server. Plasma is the actual desktop environment and runs on X11.

A customized Plasma wallpaper application provides the Wayland-capable wallpaper backend. Moonlight Nebula runs in that wallpaper surface and presents the Windows desktop stream. Apollo Nebula and Supernova provide the Linux/KDE integration, capture, streaming, and handoff path.

Organic Glass is an application shim used to build and host other OrganicOS applications. It is not Plasma, not the Windows desktop, and not the operating system.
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
- [Historical design notes](docs/) - preserved research and proposal material.

## Visuals

Public screenshots and identity assets are available in [`assets/`](assets/), including the OrganicOS boot identity, Organic Glass, KDE shell, and Input Nebula surfaces.

## Contributing

Contributions to the Linux system, desktop integration, hardware support, packaging, documentation, and local AI services are welcome. Please open an issue describing the proposed change before beginning work that affects system architecture or distribution packaging.

## License

OrganicOS is released under the MIT License. See [LICENSE](LICENSE).
