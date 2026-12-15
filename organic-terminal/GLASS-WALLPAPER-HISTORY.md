# Organic Glass — the desktop as an integration environment

**Shane Collins · OrganicOS / NovaCore · Engineering history published December 15, 2026**

Organic Glass explores a desktop in which applications, independent services, remote systems, AI assistants and visual environments participate in a coordinated workspace. The wallpaper is not merely decoration: several OrganicOS wallpaper projects turn it into an application presentation surface, with independent processes and deliberately managed connections to the surrounding Plasma desktop.

The surviving project records connect this work with the dependency and execution independence that later became central to Jellyfish's half-container philosophy.

## Dated engineering milestones

| Date | Development record |
| --- | --- |
| March 5–8, 2026 | Early OrganicOS wallpaper backups and HexRoot plugin artifacts; the surviving dates establish ongoing wallpaper experimentation. |
| March 11, 2026 | Wallpaper MCP server source preserved, with screen-saver discovery, launch, stop, restart, switching and status tools. |
| March 20–21, 2026 | Nova Terminal and panel docking sources; initial Organic Glass Git baseline committed March 21. Baseline includes terminal, notes, input interfaces, workbench previews, system tray and bundled streaming-engine artifacts. |
| March 22, 2026 | Organic Glass Live Wallpaper metadata preserved, with an integrated web surface. |
| April 4, 2026 | NovaGlass standalone transparent HUD prototype documented, with independently managed border and viewer windows and an IPC control surface. |
| April 22, 2026 | Git commits integrate the Nebula assistant bridge and listener into Organic Glass and refine bridge runtime behavior. |
| April 26, 2026 | HexaDrop application-wallpaper launcher preserved. |
| May 10–24, 2026 | Apollo configuration, Kokoro desktop applications, GTV wallpaper and configurable OrganicOS Live Wallpapers development. |
| May 25, 2026 | Application-wallpaper and XScreenSaver lifecycle and input helpers preserved. |
| June 1, 2026 | Organic Glass desktop interfaces for Home Assistant, Jellyfin, Open WebUI and OpenClaw control preserved. |
| June 16, 2026 | Working application-wallpaper and Moonlight Nebula snapshots demonstrate independent display environments within the Plasma 5/X11 desktop. |
| July 2–4, 2026 | Wallpaper launcher and lifecycle control revisions; Apollo dual-host native shell and Moonlight launcher designs and contract-test sources preserved. |
| August 14, 2026 | OrganicOS Default VM Wallpaper and QEMU/KVM guest launcher preserved, with independent display and input integration. |
| October 13–19, 2026 | Omarchy VM Wallpaper plugin and node-relay artifacts preserved. |
| November 4, 2026 | Updated Omarchy wallpaper launcher includes virtual-machine lifecycle, host-share and display integration code. |
| November 10, 2026 | Kitty terminal wallpaper renderer preserved, drawing animated graphics behind terminal text. |
| December 15, 2026 | Read-only inspection confirms the installed plugin portfolio, Organic Glass source history and active Omarchy-related input and node-relay services. |

## Organic Glass — one workspace, many environments

The March 21 Git baseline establishes an early Organic Glass application host, including a terminal interface, notes, input and phone panels, docking logic, workbench previews and streaming-engine artifacts. Later source integrates assistant requests, service discovery and lifecycle control, managed application windows, terminal sessions, input bridges and an independently launched overlay HUD.

The April 22 Git commits explicitly record integration of the Nebula bridge into the assistant panel. June application sources extend the same interface philosophy to Home Assistant, Open WebUI, Jellyfin, Kokoro and other services. These independently managed backends retain their own runtime dependencies while Organic Glass supplies a coordinated application experience.

## Wallpaper as an application surface

The inspected user-local Plasma wallpaper portfolio includes:

| Plugin or project | Engineering role |
| --- | --- |
| Organic Glass Live Wallpaper | Web-rendered application presentation in the wallpaper. |
| OrganicOS Live Wallpapers | Configurable image, animated image, video and web presentation modes. |
| OrganicOS GTV | Embedded web stream surface with configurable presentation and input settings. |
| Application Wallpaper | Upstream application-wallpaper substrate adapted for dedicated application display environments. |
| Moonlight Nebula Wallpaper Engine | Independently launched streaming client displayed within the wallpaper; June working-state records survive. |
| OrganicOS Default VM Wallpaper | QEMU/KVM guest-display integration through the wallpaper's dedicated display surface. |
| Omarchy VM Wallpaper | Guest presentation and lifecycle integration, with explicit host filesystem-sharing and input/relay components. |
| OrganicOS HexRoot | Early wallpaper experiment preserved in the local plugin portfolio. |
| Organic Kitty Wallpaper | Separate terminal graphics renderer for animated background presentation. |

The application-wallpaper approach lets the existing X11 Plasma desktop host an application-specific Wayland-compatible surface without replacing the desktop session. The June Moonlight records establish a working example with an independent Qt 6 application and an existing Qt 5 desktop. This is an application integration boundary, not a claim that a display socket alone provides a security sandbox.

The August and November VM launchers expand the same presentation idea to independently managed guest operating environments. Source inspection establishes the launcher architecture and host integration paths; no guest VM process was running during the December 15 inspection.

## AI and process-controlled visual environments

The March wallpaper MCP server exposes tools for discovering and managing visual programs, rather than merely selecting static images. The Organic Glass HUD documentation also identifies a separate process and independently controlled viewer window. The terminal graphics renderer extends the visual experiments to another execution surface.

These are examples of software-controlled presentation, application lifecycle management and independent visual components. They support the broader OrganicOS direction of allowing user interfaces and services to be coordinated without forcing every component into one executable.

The broader [Parallax Computing architectural proposal](PARALLAX-COMPUTING.md) connects these presentation environments with heterogeneous computation, independent execution and controlled interoperability.

The [Organic OS bidirectional presentation chapter](BIDIRECTIONAL-PRESENTATION-HISTORY.md) extends these NovaCore records to Apollo/Moonlight Android wallpaper and Dream integration, and a physical Android capture background with independent foreground control on Omarchy.

## Connection to Jellyfish

The recurring principle is to keep specialized execution environments independent while making their capabilities available to the larger system. Here that includes a Qt 6 streaming client alongside Qt 5 Plasma, a separate assistant listener, independent service backends, application-specific displays, and guest operating-system presentation.

The mechanisms differ: process boundaries, display protocols, API bridges, separate dependency environments and hardware virtualization each solve different problems. The historical Glass and wallpaper integrations provide context for Jellyfish's half-container design philosophy; the later Android worker isolation is documented in its own engineering record.

## Acknowledgments

Thank you to the upstream KDE Plasma and Qt communities, Sebastian Krzyszkowiak and the Application Wallpaper contributors, Moonlight, Sunshine, Apollo, QEMU/KVM, XScreenSaver, Electron, Godot, Kitty and Omarchy contributors. Shane Collins directs the OrganicOS integration, architecture, interface design and testing with AI-assisted development.

[OrganicOS home](../README.md) · [Development history](DEVELOPMENT-HISTORY.md) · [Jellyfish history](JELLYFISH-HISTORY.md) · [Independent services](SERVICE-INTEGRATION-HISTORY.md) · [Wyoming voice pipeline](WYOMING-HISTORY.md) · [Visual development gallery](gallery/README.md)

This history describes dated surviving source, configurations, Git commits and observed service state. Private source modifications, endpoints, guest data, credentials and unpublished implementation details remain private. No desktop or guest was launched or reconfigured during the December inspection.
