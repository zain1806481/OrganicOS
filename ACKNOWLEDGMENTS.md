# OrganicOS Acknowledgments

OrganicOS is an operating-system project assembled from original OrganicOS
work, modified forks, upstream projects, and system dependencies. This file
records the attribution boundaries that must remain visible when components
are published or packaged.

## OrganicOS project

Original OrganicOS documentation, coordination files, packaging work, and
original source are copyright Shane Collins and are released under the MIT
License in [`LICENSE`](LICENSE).

The MIT license at the repository root applies to OrganicOS-owned material
only. It does not relicense code copied from an upstream project or a fork.

## Modified and fork-derived components

### Moonlight Nebula

Moonlight Nebula is the custom OrganicOS client and integration path derived
from the Moonlight Qt ecosystem. Moonlight and its contributors must remain
credited. The local Moonlight-derived source identifies itself as GPLv3.
Any release containing that code must ship the applicable GPL license text,
copyright notices, source-offer obligations, and clear markings for OrganicOS
modifications.

### Apollo Nebula and Supernova

Apollo Nebula and Supernova provide the capture, streaming, host, and handoff
path used by OrganicOS. The current Apollo component declares GPL-3.0-only and
contains a project `NOTICE`; those files must remain with any redistributed
Apollo-derived component. OrganicOS-specific changes must be identified as
changes to the fork and must not be presented as the upstream Apollo project.

### Plasma wallpaper application substrate

The customized wallpaper application substrate is derived from work by
Sebastian Krzyszkowiak. The author and upstream project must remain credited.
The exact upstream license and notice file still require verification before
the substrate is redistributed as part of an OrganicOS image.

## OrganicOS applications and integrations

### Organic Glass

Organic Glass is an OrganicOS application shim used to build and host other
applications. Its source tree includes third-party dependencies, but a
complete top-level license and copyright inventory has not yet been verified.
Organic Glass must not be represented as MIT-licensed until that inventory is
complete. Marked **Needs Review** for release packaging.

### Input Nebula

Input Nebula is an integrated OrganicOS subsystem, with implementation shared
between Organic Glass and Moonlight-derived client work. Its release package
must preserve the upstream Moonlight-derived license boundary and any
third-party notices for ADB, scrcpy, Qt, KDE, and related dependencies.
It is not currently a standalone redistribution artifact.

### Input Leap

Input Leap is an upstream input-sharing project used by the system integration
path. The upstream project, copyright holders, and license must be preserved
in any package that includes its code. The exact bundled notice set is **Needs
Review** before a distribution image is published.

## KDE Plasma modifications and modules

OrganicOS includes substantial desktop integration work around KDE Plasma,
including modified Plasma behavior, System Settings integration, redesigned
widgets, and custom KDE modules.

### Apollo KDE module

The Apollo KDE/System Settings module is OrganicOS integration work around the
Apollo display, capture, and workstation path. Apollo-derived code retains the
Apollo GPL-3.0-only boundary and its notices. KDE framework and Plasma API
code retains the applicable KDE and Qt licenses. OrganicOS may identify and
copyright its original module code and modifications, but the module must not
be represented as a newly MIT-licensed replacement for KDE or Apollo.

### Plasma widgets and shell changes

Redesigned Plasma widgets, shell components, themes, and related desktop
modules must retain the original file headers, copyright notices, upstream
links, and license terms. OrganicOS changes should be marked as modifications
and documented in the component source or release notes. A visual redesign does
not remove the upstream license obligations.

The exact license inventory for each modified Plasma component is **Needs
Review** until the source tree is mapped file by file. Before packaging, each
component must have its upstream source, license, notices, and OrganicOS change
boundary recorded in the release manifest.

## Platform and system dependencies

OrganicOS also depends on Linux, KDE Plasma, Qt, X11, Wayland, GPU drivers,
Android Debug Bridge, scrcpy, Electron, Chromium, WSL2, and other project
dependencies. Their licenses belong to their respective upstream projects and
must be represented by the package manager or a generated third-party notice
bundle. OrganicOS does not claim ownership of those projects.

## Release rule

Before publishing an installer, image, package repository, or bundled binary,
the release process must record for every included component:

1. upstream project and source revision;
2. whether the component is original, linked, vendored, or fork-derived;
3. copyright and attribution notices;
4. license text and redistribution obligations;
5. the location of the corresponding source and notices in the release; and
6. the changes made by OrganicOS, where applicable.

Until that inventory is complete, the repository may document a component and
its runtime relationship, but must not claim that the entire component tree is
covered by the root MIT license.
