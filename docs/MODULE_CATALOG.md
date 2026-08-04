# OrganicOS Module Catalog

OrganicOS is a system of cooperating modules. The modules below are the
public map of the work currently found across the OrganicOS Linux workspace.
Some are active local implementations, some are upstream-derived components,
and some still require extraction and release review. A module is listed here
to explain its role, not to claim that every part is already a finished distro
package.

## Linux and KDE integration

### OrganicOS KDE shell

The KDE/Plasma layer carries the OrganicOS visual and desktop identity. It
includes shell defaults, icons, cursors, colors, boot and login visuals, lock
screen and splash previews, window decoration, application style, and Plasma
configuration work.

### OrganicOS window decoration and style

The `organic-os-decoration` work is derived from KDE Breeze and contains
KDecoration, style, shell, and theme assets. Upstream attribution and license
boundaries must remain visible when this work is published independently.

### Plasma wallpaper application integration

The wallpaper substrate allows an application or visual process to operate as
a Plasma wallpaper or screensaver surface. The upstream project credits
Sebastian Krzyszkowiak and must retain that attribution. OrganicOS uses this
substrate as an integration point for boot, animated, and live wallpaper work;
it does not claim ownership of the upstream project.

The current integration also uses this application model as a backend surface
for a Wayland wallpaper process. That backend is separate from the main Plasma
desktop session: the OrganicOS workstation currently presents a Plasma desktop
running on X11 while the customized wallpaper application provides the
Wayland-capable visual surface. This distinction matters for debugging,
packaging, and future migration work.

### Organic boot and wallpaper system

OrganicOS includes boot-loop identity, login and splash previews, animated
wallpaper assets, and experiments such as Organic AI live wallpaper and
Moonlight Nebula wallpaper. These are visual system surfaces, not separate
operating systems.

## Organic Glass application shim

Organic Glass is an Electron-based application shim and integration surface. It
is used to build and host other OrganicOS applications; it is not the Plasma
desktop and it is not the user's display environment. Its current application
surfaces include:

- launcher and app tiles;
- Organic Nexus navigation and managed application surfaces;
- assistant and assistant-text panels;
- Nova Terminal and shell workflows;
- notes, clock, calendar, appointments, and world-clock panels;
- media and file browsing surfaces;
- overlay HUD and desktop-adjacent controls;
- wrappers for Cockpit, Jellyfin, Home Assistant, OpenWebUI, and OpenClaw;
- Kokoro voice and text-to-speech panels;
- Apollo Nebula application and dashboard surfaces;
- command routing, tray integration, and local IPC.

Organic Glass is not the whole operating system or the desktop environment. It
is one application layer through which selected Linux services, applications,
and device paths are operated.

## Nebula and OpenClaw intelligence layer

Nebula and OpenClaw provide system-aware assistant and orchestration services.
The layer includes memory and project context, skills, local tools, system
mapping, event recording, service awareness, voice routing, Home Assistant
integration, module packs, and gateway control.

The intelligence layer is designed to operate through explicit tools and
security boundaries. It does not turn private memory, credentials, ADB state,
or local sockets into public release material.

## Apollo Nebula and Supernova integration

Apollo Nebula is the Linux/KDE integration and control layer for the display,
capture, and workstation bridge. Supernova is the streaming/capture host
runtime, and Moonlight Nebula is the client/receiver path. The work includes:

- Apollo host and launch integration;
- Apollo Nebula app shell and dashboard;
- Apollo Nebula KDE System Settings module work;
- GPU/display capture and workstation routing;
- Supernova host configuration and lifecycle;
- Moonlight Nebula client pairing and remote display;
- Linux and Windows handoff paths;
- Tailscale-aware private routing and diagnostics.

The important runtime arrangement is not a local Apollo desktop. OrganicOS runs
on a headless Linux server with Plasma on X11. Sebastian Krzyszkowiak's Plasma
wallpaper application is the customized application substrate for the
Wayland-capable wallpaper backend. Moonlight Nebula runs in that wallpaper
surface and presents the Windows desktop stream. Apollo Nebula and Supernova
support the capture, control, and handoff path around it.

`headless Linux -> Plasma/X11 -> wallpaper application -> Wayland surface ->
Moonlight Nebula -> Windows desktop`

This is why OrganicOS is a hybrid X11/Wayland display system. Apollo Nebula
should be documented as the integration/control layer, not as the Windows
desktop and not as a standalone application that represents the whole system.

## Input and device layer

### Input Nebula

Input Nebula integrates Android display mirroring and focused phone input with
the OrganicOS desktop, streaming client, ADB, scrcpy, pairing state, keyboard,
mouse, clipboard, focus, process recovery, and system packaging.

### Moonlight Nebula input and display path

Moonlight Nebula is the remote-display and control path that connects the
OrganicOS Linux environment to the Windows desktop and other displays. The
current system grew from a headless Linux server: OrganicOS adds a Plasma
desktop to that host, keeps the primary session on X11, and uses Apollo Nebula
and Supernova for capture, streaming, launch, and handoff. Moonlight Nebula
then presents that stream remotely and carries the paired control path back to
Linux. Input Nebula supplies the focused Android/device input path alongside
this stream, rather than replacing Moonlight.

In practical terms, the path is:

`Windows desktop or remote display -> Moonlight Nebula -> Supernova/Apollo
capture and stream -> OrganicOS Plasma/X11 host -> Organic Glass and system
services`

Android control follows a parallel path through `Input Nebula -> ADB/scrcpy ->
focused device input`, with explicit pairing and private-socket boundaries.
This is why Input Nebula, Moonlight Nebula, Apollo Nebula, Organic Glass, and
the KDE layer are documented as cooperating OS modules instead of unrelated
plugins.

### Input Leap

Input Leap provides shared keyboard and mouse paths between systems and
pre-login or desktop sessions. Its configuration, SDDM path, service lifecycle,
and recovery behavior are part of the input boundary.

### Android and device tools

The device layer also includes wireless ADB discovery and pairing, phone shell
paths, scrcpy sessions, DroidCam/VNC experiments, Waydroid and Android runtime
experiments, and connected display or television control.

## Voice, media, and local services

- **Kokoro**: local text-to-speech and voice media generation surfaces,
  including Organic Glass panels and browser side-panel integration.
- **Whisper and openWakeWord**: speech recognition and wake-word paths under
  the local assistant service layer.
- **Home Assistant**: local automation, entity inventory, and service calls.
- **Ollama and OpenWebUI**: local model and web-interface paths.
- **Jellyfin and Cockpit**: media and system administration surfaces exposed
  through Organic Glass wrappers.
- **Tailscale Serve**: private HTTPS routing for selected local services,
  subject to public-release security review.

## Studio and cockpit surfaces

The Audacity Persona Studio and Cockpit workspaces are development and media
surfaces connected to the broader OrganicOS experience. They provide visual
studio, voice, dashboard, branding, and media-control experiments. They are
documented as integrations and sandboxes until their source boundaries and
release licenses are reviewed.

## Documentation and system mapping

The Portal, repository map, documentation inventory, Nebula System Map MCP,
event recorder, command references, and release-boundary documents make the
system understandable. This documentation layer is part of the product: a
system this integrated must be explainable, diagnosable, and recoverable.

## Licensing and release boundary

Each module remains subject to the license of the source it uses. This includes
the modified Plasma shell and System Settings work, the Apollo KDE module, and
the redesigned Plasma widgets. OrganicOS may document and package its own
integration work, but it does not silently relicense KDE, Qt, Apollo, Plasma,
or widget source as MIT. Original headers, copyright notices, upstream links,
and license files must remain with the corresponding component.

The catalog describes the architecture and current work. It does not mean
that every module is already a standalone public package. Before a module is
released, OrganicOS must record its source revision, upstream attribution,
license, build path, tests, security model, runtime dependencies, and place in
the OrganicOS installer or image. File-level license review remains required
for the modified Plasma and widget trees.
