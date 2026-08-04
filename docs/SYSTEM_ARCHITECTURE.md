# OrganicOS System Architecture

OrganicOS is a layered Linux operating system. Each layer has a responsibility,
but the system is designed so the layers work as one operating environment.

## Layer 1: Linux base and hardware

The base layer is Linux, including the kernel, graphics stack, drivers, device
permissions, networking, storage, process supervision, and system services.
This layer is responsible for reliable hardware access and the security
boundaries that higher layers depend on.

## Layer 2: OrganicOS desktop and hybrid display model

The desktop layer is based on Linux and KDE/Plasma technologies. It provides
the visible operating environment, window and display behavior, launchers,
panels, shell integration, themes, boot visuals, and user-facing system
controls.

OrganicOS runs on a headless Linux server, but the operating system still
provides a complete Plasma desktop session. The current Plasma session runs on
X11. The visible Windows desktop is delivered into the Linux desktop through
the hybrid wallpaper/display path described below; it is not the Linux host's
local desktop being mistaken for a Windows installation.

Organic Glass is an OrganicOS application shim in this layer. It is used to
build and host other OrganicOS applications and integration surfaces. It can
provide launchers, controls, terminal, utilities, assistant surfaces, and
system workflows, but it is not the Plasma desktop, the Windows desktop, or the
operating system.

## Layer 3: Hybrid wallpaper and remote desktop path

OrganicOS uses Sebastian Krzyszkowiak's Plasma wallpaper application as the
application substrate for a customized wallpaper backend. That backend creates
the Wayland-capable wallpaper surface inside the Plasma desktop while the
desktop session itself remains X11. This X11 desktop plus Wayland wallpaper
backend is the defining hybrid display arrangement.

Moonlight Nebula runs through that wallpaper path. Apollo Nebula and Supernova
provide the capture, streaming, host, and handoff infrastructure; Moonlight
Nebula receives the stream and presents the Windows desktop inside the
wallpaper surface. The result is a Windows desktop visible through the Linux
host's Plasma wallpaper while OrganicOS remains the underlying Linux operating
system.

The direction is:

`headless Linux server -> Plasma/X11 -> customized Plasma wallpaper application
-> Wayland wallpaper surface -> Moonlight Nebula -> streamed Windows desktop`

Apollo Nebula is the Linux/KDE integration and control boundary for this path.
It is not the desktop being shown in the wallpaper and it should not be
described as a standalone Apollo application screenshot.

## Layer 4: Windows extended-monitor and WSL2 bridge

The Windows endpoint uses a custom Moonlight Nebula fork to receive the Linux
desktop stream. Windows presents that stream through an extended monitor, so
the Linux Plasma desktop can be used from the Windows workstation while the
headless Linux unit remains the host system.

The custom Apollo Nebula/Supernova path uses GPU capture on the headless unit
and carries the stream to the Windows-side Moonlight client. This is a remote
desktop and display path, not a claim that Windows is the underlying OrganicOS
kernel.

OrganicOS also has a working WSL2 environment. The WSL2 integration is a
bridge layer between Windows and OrganicOS: it provides a Linux runtime and
integration target on Windows while the native headless Linux installation
remains the primary operating-system host. The two paths are related, but WSL2
should not be documented as identical to the native distribution image.

## Layer 5: Assistant and automation

Nebula and OpenClaw provide the assistant and orchestration layer. This layer
connects memory, skills, local tools, command flow, voice paths, service
awareness, documentation, and system mapping.

The assistant is not the operating system by itself. It is one system layer
that operates through explicit tools and security boundaries.

## Layer 6: Services and applications

Local services provide voice, media, automation, dashboards, APIs, and device
bridges. Applications use those services through documented interfaces rather
than embedding unrelated copies of system state.

Input Nebula belongs here as an integrated subsystem. It crosses the desktop,
streaming client, ADB and scrcpy device path, input focus, clipboard, pairing,
and system packaging boundaries.

## Layer 7: Streaming and connected devices

Moonlight Nebula, Supernova, Apollo Nebula, Android, phones, televisions,
Input Leap, and remote displays extend the system beyond one local monitor.
The Windows desktop wallpaper stream is the primary remote-display path; Android
and phone control are parallel connected-device paths.

## Layer 8: Distribution and recovery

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
