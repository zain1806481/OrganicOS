# OrganicOS — Kokoro speech and accessibility integration

**Shane Collins · NovaCore · Engineering history published December 15, 2026**

Speech should be a capability of the operating environment, not something confined to one application. OrganicOS brings Kokoro's neural speech synthesis into desktop accessibility, command-line workflows, application interfaces and local AI through a shared speech backend.

This work reflects a recurring OrganicOS engineering principle: preserve the independent environment required by a component while enabling it to cooperate with the surrounding system. That principle later became a central part of the Jellyfish half-container architecture.

## Development milestones

| Date | Accomplishment |
| --- | --- |
| September 2025 | Kokoro/FastKoko source artifacts preserved on NovaCore with September 8–9 file dates. These establish the age of the surviving upstream artifacts, not the date of Shane's original integration. |
| January 13, 2026 | Creation of the surviving Kokoro API service container, as recorded by its container metadata. |
| January 19, 2026 | Original Kokoro Say command-line bridge and early Orca/Speech Dispatcher integration files. The preserved script submits text to the speech service and plays the resulting audio through the desktop audio system. |
| January 20, 2026 | Speech Dispatcher configuration and Kokoro speech-module revisions, enabling a separate neural speech backend to serve desktop accessibility clients. |
| May 10–12, 2026 | Desktop launchers and early Kokoro application interfaces developed. |
| May 18, 2026, 10:49 AM CDT | Global speech-reader development snapshot preserved, including the earlier Kokoro Say bridge and KDE shortcut configuration. |
| May 18, 2026, 11:57 AM CDT | Orca voice-selection integration snapshot preserved. Saved Orca settings select the Kokoro Speech Dispatcher backend. |
| May 18, 2026, 12:07 PM CDT | Kokoro Speak Out Loud interface development snapshot. |
| May 18, 2026, 7:33 PM CDT | KDE accessibility and Kokoro Speak Out Loud integration snapshot, with speech, voice and speed controls. |
| May 19, 2026 | FastKoko browser side-panel extension preserved, connecting browser reading workflows to the local speech service. |
| May 22, 2026 | KRunner voice-input integration and separately managed faster-whisper transcription services. |
| May 24, 2026 | OrganicOS Kokoro Plasma widget configuration and speech/transcription bridge scripts. |
| December 13, 2026 | NovaCore P620 Kokoro research workspace and imported runtime/model artifacts preserved for further engineering. |
| December 15, 2026 | Live Kokoro API verification: 67 voice catalog entries and a successful synthesis request returning 101,772 audio bytes, HTTP 200. |

## Kokoro Say — bringing speech to the system

The January Kokoro Say script established a simple but useful connection between command-line text, a separately hosted Kokoro synthesis service and desktop audio playback.

By May, the surviving implementation had evolved into a richer Python-based speech bridge with text cleanup, paragraph and sentence chunking, voice and speaking-rate selection, configurable playback, and interruption handling. A global reader integration adds the ability to read selected text, and a voice-picker interface retrieves choices from the speech service.

These integrations make speech available to multiple workflows without requiring every application to embed the synthesis engine or carry its own model dependencies.

## Orca and Speech Dispatcher

The accessibility work connects the Orca screen reader to Kokoro through Speech Dispatcher. A preserved May 18 configuration identifies Kokoro as the selected speech backend, while the current Speech Dispatcher configuration registers a Kokoro module and selects it as the default.

The saved and current integration files show how text, voice and speaking-rate settings are handed to Kokoro Say, which requests speech from the separate synthesis service and returns the result to the desktop audio environment. The current module contains 67 voice declarations, and the live service independently returned 67 voice catalog entries during the December 15 inspection.

This is a meaningful accessibility integration: a neural speech engine can participate in an established Linux screen-reader workflow without requiring the screen reader itself to incorporate the model runtime.

## A shared speech capability across OrganicOS

The preserved work extends beyond a command-line utility or screen reader. It includes Kokoro Speak Out Loud, a desktop launcher and voice picker, a global selection reader, a browser side panel, KDE accessibility controls and a Plasma widget with speech and transcription integration. KRunner voice-input work also uses separately managed transcription services.

These components demonstrate the direction of OrganicOS speech engineering: a common capability available through multiple interfaces, with each interface retaining its own role and dependency environment.

## Connection to Jellyfish

The Kokoro implementation is a historical example of the architectural principles later formalized in Jellyfish:

- Separate the speech engine's model and runtime dependencies from desktop clients.
- Maintain an explicit communication boundary so applications can request speech.
- Reuse the same backend across otherwise independent interfaces.
- Integrate audio and accessibility capabilities without forcing the surrounding desktop to adopt the backend's entire dependency environment.

The existing NovaCore Kokoro API runs in a conventional container. Its desktop-side bridges and independent service integration illustrate the half-container philosophy; they are not evidence that the current Jellyfish Android isolation implementation was already in use in January. The engineering heritage lies in the separation of dependencies and deliberate cooperation between components.

## Current verification

On December 15, a read-only inspection found the running Kokoro API container, the live voice catalog, preserved integration artifacts, and active transcription services. A small neutral synthesis request completed successfully without playing or retaining the output. Orca was not running during the inspection, so the historical Orca configuration was verified from saved files rather than a fresh end-to-end screen-reader test.

## Wyoming and Home Assistant voice integration

March–April 2026 records also establish a Wyoming-compatible speech adapter configured for Kokoro, working alongside faster-whisper and a custom Nebula openWakeWord model in saved Home Assistant Assist pipelines. [Read the dated Wyoming voice engineering record](WYOMING-HISTORY.md).

## Acknowledgments

Thank you to the creators of Kokoro (hexgrad), the FastKoko/Kokoro-FastAPI developers, Orca and GNOME accessibility contributors, Speech Dispatcher, PipeWire, KDE Plasma, faster-whisper and the wider open-source community. Their work makes these integrations possible.

Shane Collins directs the OrganicOS integration, interface development, testing and system architecture with assistance from ChatGPT and Codex. The aim is to make useful speech technology more accessible across the entire operating environment.

[OrganicOS home](../README.md) · [Development history](DEVELOPMENT-HISTORY.md) · [Jellyfish half-container history](JELLYFISH-HISTORY.md) · [Visual development gallery](gallery/README.md)

This public record describes engineering outcomes and integration principles. Private implementation source, voice samples, system configurations and unpublished research remain private.
