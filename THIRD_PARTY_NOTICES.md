# Third-Party Notices

This file is the public index for third-party license material used by or
planned for OrganicOS. It is intentionally separate from the root
[`LICENSE`](LICENSE), which covers OrganicOS-owned material only.

## Current placement policy

- Keep the root `LICENSE` for OrganicOS-owned MIT-licensed work.
- Keep each fork's original `LICENSE`, `COPYING`, `NOTICE`, and copyright files
  beside that fork's source when the source is brought into this repository.
- Put generated dependency notices beside the release artifact under a
  release-specific `licenses/` or `third-party/` directory.
- Do not replace an upstream license with the OrganicOS MIT license.
- Do not publish a binary without the corresponding source, notices, and
  license obligations required by its upstream license.

## Verified in the current source audit

| Component | Relationship | License evidence | Release status |
| --- | --- | --- | --- |
| OrganicOS-owned files | Original project material | Root `LICENSE` | MIT; active |
| Moonlight-derived client | Custom fork/integration | Local source `LICENSE` | GPLv3 boundary; preserve notices |
| Apollo Nebula/Supernova | Custom fork/integration | Component `LICENSE`, `NOTICE`, and CMake declaration | GPL-3.0-only boundary; preserve notices |

## KDE and Plasma work

The OrganicOS desktop includes modified Plasma behavior, System Settings
modules, an Apollo KDE module, and redesigned widgets. These are not covered
automatically by the repository MIT license. Each component must retain the
license and copyright headers of the KDE, Plasma, Qt, Apollo, or other upstream
source it contains, with OrganicOS modifications identified separately.

The complete file-level inventory for those changes is **Needs Review** before
an installer or image is distributed.

## Needs Review before redistribution

- Organic Glass top-level license and dependency inventory.
- Sebastian Krzyszkowiak's wallpaper application substrate license and notices.
- Input Leap's exact bundled license and notices.
- Modified Plasma shell, System Settings modules, Apollo KDE module, and
  redesigned widget file-by-file license and copyright inventory.
- The complete Qt, KDE, Electron, Chromium, scrcpy, ADB, driver, and other
  transitive dependency notice set for each installer or image.

The authoritative attribution summary is in
[`ACKNOWLEDGMENTS.md`](ACKNOWLEDGMENTS.md). This index is not a substitute for
shipping the actual license texts and notices with a release.
