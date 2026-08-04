# OrganicOS System Architecture

OrganicOS is a layered Linux operating system. Each layer has a responsibility,
but the system is designed so the layers work as one operating environment.

## Layer 1: Linux base and hardware

The base layer is Linux, including the kernel, graphics stack, drivers, device
permissions, networking, storage, process supervision, and system services.
This layer is responsible for reliable hardware access and the security
boundaries that higher layers depend on.

## Layer 2: OrganicOS desktop

The desktop layer is based on Linux and KDE/Plasma technologies. It provides
the visible operating environment, window and display behavior, launchers,
panels, shell integration, themes, boot visuals, and user-facing system
controls.

Organic Glass is a major desktop surface in this layer. It brings together
panels, assistant views, terminal and utility surfaces, media controls, and
desktop-adjacent workflows.

## Layer 3: Assistant and automation

Nebula and OpenClaw provide the assistant and orchestration layer. This layer
connects memory, skills, local tools, command flow, voice paths, service
awareness, documentation, and system mapping.

The assistant is not the operating system by itself. It is one system layer
that operates through explicit tools and security boundaries.

## Layer 4: Services and applications

Local services provide voice, media, automation, dashboards, APIs, and device
bridges. Applications use those services through documented interfaces rather
than embedding unrelated copies of system state.

Input Nebula belongs here as an integrated subsystem. It crosses the desktop,
streaming client, ADB and scrcpy device path, input focus, clipboard, pairing,
and system packaging boundaries.

## Layer 5: Streaming and connected devices

Moonlight/Supernova, Apollo-related capture work, Android, phones, televisions,
Input Leap, and remote displays extend the system beyond one local monitor.
These paths are part of the operating model because OrganicOS is intended to
remain usable across screens, devices, and remote sessions.

## Layer 6: Distribution and recovery

The distribution layer turns the system into something that can be installed,
updated, rolled back, diagnosed, and recovered. It includes package manifests,
image or installer builds, checksums, release notes, upgrade policy, recovery
media, and public documentation.

This layer is not complete yet. The project must not claim a finished distro
image until these workflows are reproducible and tested.

## Security boundaries

Private device pairing, ADB authorization, local control sockets, credentials,
tokens, local network addresses, runtime databases, and assistant memory must
remain outside public release artifacts. Public interfaces should expose only
narrowly allowlisted actions with explicit authentication and authorization.
