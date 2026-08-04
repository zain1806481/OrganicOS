# How OrganicOS Works

OrganicOS works as a coordinated stack rather than a single executable.

## At startup

Linux boots the supported hardware and starts the system services. The KDE and
OrganicOS desktop layers establish the display, windows, input, shell, and
desktop integration. Organic Glass and related surfaces then provide the
user-facing control areas.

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

Streaming and capture infrastructure allows the system to be used through
remote displays and Windows or other client handoffs. Android and phone paths
extend the interaction model beyond the local Linux monitor.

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
