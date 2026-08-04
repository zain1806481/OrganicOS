# OrganicOS Project Status

## Identity

OrganicOS is the name of the Linux distribution and complete operating-system project. It is not a plugin, extension, theme, or standalone AI assistant.

The public project portal is [organic-os.org](https://organic-os.org/).

## Scope

The project includes the operating system layer and the software around it:

- Linux base and system configuration
- OrganicOS desktop and KDE integration
- hardware, display, input, and device services
- local AI, voice, and automation services
- packaging, installation, recovery, and update workflows

## Repository boundary

This repository currently contains the public design record and early planning material. It is not yet the complete source tree for an installable OrganicOS distribution. The implementation is spread across related OrganicOS projects while the architecture and packaging boundaries are being consolidated.

## Release criteria

OrganicOS should be presented as a distributable operating system when the project has all of the following:

1. A reproducible build process.
2. A documented Linux installation or image-generation workflow.
3. A defined package and update strategy.
4. Verified hardware and desktop integration for the supported target system.
5. Recovery and rollback documentation.

Until then, public descriptions should call OrganicOS an operating-system project under active development and should avoid implying that this repository is already a finished installer or release image.

## Historical material

The files in `docs/archive/legacy-concepts/` are retained as dated historical notes. They document earlier speculative directions and are not the current product definition, release promise, or technical baseline for OrganicOS.
