# OrganicOS — independent services, connected desktop

**Shane Collins · NovaCore · Engineering history published December 15, 2026**

Home Assistant, Open WebUI and Jellyfin illustrate another recurring OrganicOS design pattern: retain the independent runtime required by each service while integrating its capabilities into one desktop and AI-assisted operating environment. The engineering work includes runtime deployment, interface adaptation, service communication and compatibility bridges.

## Dated development record

| Date | Engineering milestone |
| --- | --- |
| September 29, 2025 | Open WebUI's dedicated Python 3.12 environment and system service established in the surviving NovaCore records. System Python packages are excluded from its environment. |
| November 16, 2025 | Preserved Jellyfin 10.11.3 distribution archive. |
| November 27, 2025 | Jellyfin native launch script and independent system service recorded. |
| December 20–21, 2025 | Dedicated Home Assistant Python environment and native service configuration established; Home Assistant 2025.1.4 package metadata preserved. |
| December 21–25, 2025 | Home Assistant integration entries for casting, DLNA media, smart-home devices and Android TV recorded. |
| January 19, 2026 | Additional Home Assistant service configuration preserved, using its dedicated Python runtime. |
| March 26–April 2, 2026 | Home Assistant voice ecosystem expanded with Rhasspy/Wyoming integration records and separately deployed Whisper, wake-word and OpenAI-compatible voice-service containers. |
| June 1, 2026 | Organic Glass desktop applications and launchers for Home Assistant, Open WebUI and Jellyfin developed. Separate persistent application profiles, desktop window and tray integration, and service-specific navigation handling are present in the surviving sources. |
| June 1, 2026 | Open WebUI 0.9.5 dependency update and migration backups preserved. Jellyfin 10.11.10 runtime archives and previous-version backup preserved; desktop playback presentation adaptation developed. |
| June 13, 2026 | Nebula Open WebUI compatibility bridge recorded, with HTML, CSS and response-header adaptation. |
| June 19–20, 2026 | Hermes dashboard and gateway integration, Reflex compatibility bridge and Home Assistant integration configuration recorded. |
| December 15, 2026 | Read-only service inspection: Home Assistant, Open WebUI and Jellyfin all returned HTTP 200. Nebula's Open WebUI compatibility bridge, Hermes gateway and Reflex bridge were active. |

## Home Assistant — connecting the operating environment to devices

NovaCore's Home Assistant installation maintains an independent Python dependency environment instead of relying on the system-wide Python package set. Saved integration records establish connected capabilities including casting, media discovery, Android TV, smart-home devices and voice services.

Shane's Organic Glass integration adds a dedicated desktop application, independent persistent browser profile, tray controls and application-specific navigation. The Hermes gateway also has a Home Assistant integration configuration dated June 20. This brings home automation into the wider OrganicOS interface and service architecture.

The voice subsystem illustrates a mixed execution model: Home Assistant runs in its own native Python environment, while separately hosted Wyoming speech and wake-word services cooperate with it. The Whisper and wake-word containers were running at the time of inspection. The historical OpenAI-compatible Wyoming container was stopped.

The [Wyoming and Nebula voice pipeline history](WYOMING-HISTORY.md) documents the preserved Kokoro adapter configuration, Whisper and custom wake-word services in greater detail.

## Open WebUI — independent AI backend, integrated experience

Open WebUI operates as a separate native service with its own Python environment. The Organic Glass desktop application brings it into the OrganicOS workspace, while Nebula's compatibility bridge adapts web presentation and response handling for the integrated interface.

The June 20 Hermes/Reflex bridge adds an OpenAI-compatible chat-completion interface, with request handling and response-streaming code connecting assistant workflows to the wider system. This is more than a desktop shortcut: the preserved code includes protocol and presentation adaptation, and the relevant bridge services were active during the December inspection.

Ollama was also running on NovaCore in its own service container during the inspection.

## Jellyfin — independent native media runtime

The November 2025 Jellyfin service and launch script establish a historical native media-server environment. Its later runtime includes its own .NET 9 framework components. The June 2026 migration artifacts preserve the previous installation and the newer version-specific runtime.

Shane's Organic Glass Jellyfin application adds a dedicated desktop window, tray interface, independent persistent web profile, application-specific navigation, fallback handling and a playback presentation adjustment. The surviving player adaptation applies custom CSS and ensures audio is not muted.

The media server continues to operate independently of the desktop application that presents it.

## Relationship to Jellyfish

These are additional historical examples of the principles that inform Jellyfish's half-container architecture: dependency independence, independent execution, defined communication boundaries and integration with the larger computing environment.

The underlying technologies differ. Python virtual environments separate package dependencies, native service boundaries separate application lifecycles, containers host some supporting services, and desktop wrappers retain application-specific browser state. These are not interchangeable with kernel-enforced workload isolation. The common engineering philosophy is to make independently managed components cooperate without forcing them to share every dependency or execution context.

Jellyfish's December Android worker-isolation and Redis recovery achievements are documented separately in the [Jellyfish engineering history](JELLYFISH-HISTORY.md).

## Acknowledgments

Thank you to the developers and communities behind Home Assistant, Open WebUI, Jellyfin, Ollama, Wyoming, Rhasspy, Whisper, openWakeWord, Electron, Python, .NET and the related upstream projects. Shane Collins directs the OrganicOS integration and interface work with AI-assisted engineering, including ChatGPT and Codex.

[OrganicOS home](../README.md) · [Development history](DEVELOPMENT-HISTORY.md) · [Jellyfish history](JELLYFISH-HISTORY.md) · [Kokoro speech integration](KOKORO-HISTORY.md)

The dated record reflects surviving artifacts, saved configurations and live service checks, rather than an assertion of the first invention date. The December inspection verified service responses and bridge activity; it did not operate home devices, initiate media playback or run a new end-to-end assistant conversation. Private source, credentials, device inventories and system configurations remain private.
