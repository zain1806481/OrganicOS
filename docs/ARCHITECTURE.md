# OrganicOS Architecture

OrganicOS is a Linux operating-system project made of cooperating layers. The name describes the integrated system, not a single plugin or assistant process.

## Layers

1. **Linux system**: kernel, boot, firmware-facing configuration, drivers, services, users, storage, networking, and update/recovery behavior.
2. **OrganicOS desktop**: KDE/Qt desktop integration, shell surfaces, window styling, launcher, terminal, panels, and system controls.
3. **Integrated applications and subsystems**: desktop-facing capabilities such as Input Nebula, media, streaming, voice, and device-control features. These are released with the system when they depend on OrganicOS services and policy.
4. **Local services**: assistant, voice, automation, device bridges, and other loopback or system services used by the desktop and applications.
5. **Packaging and release**: reproducible builds, package metadata, installers, images, signatures, upgrade paths, and rollback documentation.

## Ownership boundaries

- The distribution boundary owns system configuration, packaging, installation, and release automation.
- Desktop components own their user-facing shell and KDE integration.
- Independent applications own their UI, runtime dependencies, security model, and application-level installers. Integrated subsystems such as Input Nebula additionally depend on OrganicOS services, device policy, and image-level packaging.
- External or fork-derived code keeps its upstream license and attribution. It is not silently relicensed as OrganicOS code.

## Current integration model

The implementation is currently distributed across related source trees while the public release boundary is rebuilt. The repository map records those sources and their current status. A component is not called part of a release until its source boundary, license, build, runtime dependencies, and validation evidence are documented.
