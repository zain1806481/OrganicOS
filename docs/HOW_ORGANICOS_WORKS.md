# How OrganicOS Works

OrganicOS works as a coordinated stack rather than a single executable.

## At startup

Linux boots the headless server hardware and starts the system services. KDE
starts the Plasma desktop session on X11. OrganicOS then starts the customized
wallpaper application backend, which provides the Wayland-capable wallpaper
surface used by the remote desktop stream.

This is a hybrid display system: the host desktop is Plasma/X11, while the
wallpaper surface is provided through the Wayland-capable application backend.
Organic Glass is an application shim used to build and host OrganicOS
applications around that desktop. It is not the desktop session and it is not
the desktop stream itself.

## During normal use

The desktop presents local applications and system controls. Nebula and
OpenClaw provide assistant-aware routing to approved tools and services. Voice,
automation, media, documentation, and system maps remain local services or
explicitly controlled integrations.

The important design principle is that the assistant does not receive
unrestricted access merely because it can understand a request. Actions are
routed through tools, permissions, service boundaries, and observable runtime
state.

## Across displays and devices

Apollo Nebula and Supernova provide the Linux-side capture, host, and KDE
integration boundary. Moonlight Nebula is launched into the customized Plasma
wallpaper surface, where it receives and renders the Windows desktop stream.
This is how a headless Linux server presents the Windows desktop through its
Plasma desktop without changing the underlying operating system.

The primary path is:

`Linux headless host -> Plasma/X11 -> Wayland wallpaper backend -> Moonlight
Nebula -> Windows desktop stream`

## Windows endpoint and WSL2 bridge

On the Windows side, a custom Moonlight Nebula fork receives the Linux desktop
through an extended monitor. The custom Apollo Nebula/Supernova implementation
uses GPU capture on the headless Linux unit, so the Windows display is a view
of the Linux-hosted OrganicOS desktop rather than the source of that desktop.

OrganicOS also runs in a working WSL2 environment. WSL2 acts as a bridge layer
for Windows integration and Linux tooling. It is an additional OrganicOS
runtime target connected to the Windows host, while the headless Linux machine
remains the primary native operating-system environment.

Android and phone paths extend the interaction model alongside this stream.

Input Nebula coordinates phone mirroring and focused input through the desktop,
streaming client, ADB/scrcpy path, and device session state. Pairing and device
control remain explicit. The feature is therefore part of the OrganicOS system
and cannot be accurately represented as an unrelated plugin.

## During maintenance

The operating system must remain diagnosable. Documentation records the source
map, service boundaries, supported paths, known limitations, and recovery
procedures. Changes should be validated against the running system without
publishing private runtime state.

## During release

A release will pin source revisions and dependencies, build a reproducible
image or package set, run system and functional tests, produce checksums, and
document installation, upgrade, rollback, and recovery. Until that process is
complete, OrganicOS is an active operating-system project rather than a claimed
finished distribution release.
