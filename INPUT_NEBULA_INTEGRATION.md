# Input Nebula Integration

Input Nebula is an integrated OrganicOS subsystem for Android display
mirroring and focused phone input. It is part of the operating-system
experience, not a browser plugin, extension, theme, or independently useful
desktop add-on.

## System boundary

The feature spans several OrganicOS layers:

- the OrganicOS desktop and device-facing UI;
- the Moonlight-derived streaming client and its phone input transport;
- the host-side scrcpy launch and device discovery services;
- ADB pairing, authorization, reconnect, and failure handling;
- display placement, focus, keyboard, mouse, clipboard, and session state;
- the eventual OrganicOS image, installer, updates, and recovery path.

Because these pieces are coupled, the public repository must not present the
current client binary or a tarball as a complete Input Nebula release. A
working binary from a development checkout is not a portable operating-system
component.

## Current source locations

The implementation is currently distributed across the local Organic Glass
and Moonlight-derived worktrees. See `docs/REPOSITORY_MAP.md` for the source
ownership and import rules. The checked-in `apps/input-nebula/` directory is
coordination documentation and packaging planning, not a claim that the
subsystem has been extracted into a standalone application.

## Release gate

Input Nebula is ready for public release only as part of a versioned OrganicOS
Linux image or a separately versioned system component with all of the
following:

- a pinned source manifest and preserved upstream licenses;
- a reproducible image or system-package build;
- an installer, upgrade, rollback, and recovery path;
- authenticated and documented device pairing and control boundaries;
- functional tests across discovery, pairing, mirroring, input focus,
  reconnect, clipboard, shutdown, and failure recovery;
- release notes and checksums tied to the OrganicOS system version.

Until that gate is met, the correct status is `Integrated subsystem - release
deferred`, not `standalone app available`.
