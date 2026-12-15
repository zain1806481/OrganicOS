# Jellyfish — the evolution of the half-container

**Shane Collins · OrganicOS · Historical engineering record published December 15, 2026**

Jellyfish grew from a practical question: how can independently developed software, incompatible dependencies and different execution environments work together without destabilizing the system around them?

The half-container is Shane's approach to that problem. Its purpose is to separate execution and dependencies where necessary, while retaining deliberately managed access to the capabilities of the larger operating environment. The objective is cooperation as well as independence.

The name Jellyfish came later. Earlier OrganicOS work on NovaCore explored these principles through service boundaries, dependency-specific environments and independently launched applications. The following timeline connects those Linux engineering milestones to the Android-native isolation and execution work completed in December.

## Development timeline

| Date | Engineering milestone | Evidence examined |
| --- | --- | --- |
| October 17, 2025 | Separately installed Boost 1.89 dependency tree on NovaCore. An early example of maintaining version-specific libraries. | Existing local dependency directory and modification date; exact original application use not established. |
| February 7, 2026 | OrganicOS-specific Boost 1.88 dependency tree preserved separately from system libraries. | Dedicated dependency directory and modification date; historical build selection not established by this artifact alone. |
| April 29, 2026 | Apollo service-boundary design separated the streaming service's identity, display and runtime configuration while retaining intended graphics, audio and input access. | Dated service units, installation script and design documentation. |
| May 6, 2026 | Apollo startup and existing-desktop capture integration refined, addressing service ordering and display authorization. | Dated service configuration and installation script; accompanying design notes. |
| May 10–12, 2026 | Apollo's KDE configuration interface built against Qt 5 and KDE Frameworks 5 to fit the existing Plasma desktop. | Build cache, install manifest, CMake configuration and saved interface milestone. |
| June 8, 2026 | Custom Qt Quick 3D 5.15.13 dependency build and targeted KWin configuration preserved a compatible library and QML environment. | Dated build directory and service-specific configuration. |
| June 16, 2026, 6:37 PM CDT | Plasma 5 application-wallpaper compatibility restored after Qt 6-style QML imports were rejected. A separately launched application was integrated into the existing desktop through a dedicated display environment. | Working-state freeze point, diagnostic notes and saved launch configuration. |
| June 16, 2026, 8:29 PM CDT | Moonlight Nebula running within a dedicated wallpaper application environment alongside Plasma 5. | Working-state freeze point, saved process list, launcher and display-integration records. |
| July 14, 2026, 10:42 PM CDT | Apollo Supernova working GPU capture and encoding preserved, demonstrating continued integration with physical graphics hardware. | Recorded active service, GPU utilization, capture logs, compiled binary and checksum manifest. |
| August 5, 2026 | Surviving compiled Moonlight Nebula executable links against Qt 6 while NovaCore's Plasma desktop remains Qt 5-based. | Executable modification date, ELF dependency inspection and Qt 6 build-tool selection. |
| December 12–14, 2026 | Jellyfish's native Android worker isolation and independent workload state demonstrated. | Recorded device isolation tests, denied cross-worker access, independent lifecycle and successful checkpoint restoration. |
| December 14, 2026 | Concurrent Redis 8.12.2 execution and recovery through the Docker CLI and Jellyfish/Ephyra. | Recorded fixed-profile workload tests, independent database contents, restart recovery and durable recovery results. |
| December 14, 2026 | Jellyfish Native Engine developer source preview published. | [Published preview branch](https://github.com/zain1806481/OrganicOS/tree/jellyfish-preview-v0.1.0/jellyfish). |
| December 15, 2026 | Historical NovaCore and Android evidence reviewed and connected in this engineering record. | Read-only inspection of saved development artifacts and current binary dependencies. |

## The compatibility problem — Qt 5 and Qt 6

A particularly useful example is the integration of Moonlight Nebula with the Plasma 5 desktop. NovaCore's Plasma Shell and KWin were confirmed to use Qt 5.15.13. The surviving Moonlight Nebula executable requires Qt 6 libraries, including Qt Core, Gui, QML and Quick.

The June 16 records show why dependency and application boundaries matter: Qt 6-style QML imports were not compatible with the Qt 5 wallpaper host. The host-side interface was restored to a compatible configuration, while the separately launched Moonlight application could operate in its own execution environment and still be presented within the desktop.

Qt 5 and Qt 6 can coexist as separate processes; Jellyfish's wider architectural goal is to make such coexistence, dependency management and integration an intentional part of the operating environment.

## Apollo — independence without losing hardware capabilities

The April service-boundary work is another early example of this approach. The design separated the streaming backend's execution context from the desktop, while providing the access needed for graphics, audio and input. The subsequent May changes refined integration with the existing display, and the July working-state record documents successful NVIDIA GPU capture and encoding.

The point is not that every historical Apollo configuration was the same as today's Jellyfish implementation. It is that the same recurring design problem — maintaining independent environments that can cooperate — informed the evolution of OrganicOS.

## Another historical example — Kokoro speech integration

January 2026 Kokoro Say and Speech Dispatcher records show a separate speech-synthesis environment serving desktop clients through an integration bridge. The May Orca, global reader, KDE and application interfaces expand that principle into shared operating-system speech capabilities. The existing Kokoro backend uses a conventional container; the related Jellyfish design principle is dependency independence combined with deliberate cooperation. [Read the dated speech and accessibility engineering record](KOKORO-HISTORY.md).

## Independent services and the Organic Glass desktop

Additional NovaCore records establish independent Open WebUI, Jellyfin and Home Assistant runtime environments dating to 2025, with custom desktop and service integration developed in June 2026. These provide further examples of dependency separation and deliberate cooperation using native services, virtual environments and containers. [Explore the dated Home Assistant, Open WebUI and Jellyfin integration record](SERVICE-INTEGRATION-HISTORY.md).

## Wyoming — cooperating speech engines

March–April 2026 voice records show independent wake-word, transcription and Kokoro synthesis environments coordinated through Wyoming and Home Assistant. This is another example of dependency separation with a shared communication protocol. [Read the dated Wyoming voice pipeline history](WYOMING-HISTORY.md).

## Organic Glass and independent visual environments

March–November 2026 records document a separate application host, assistant listeners, application-specific displays, streaming and VM wallpaper launchers. These show the recurring OrganicOS approach of retaining independent execution contexts while integrating their capabilities with the surrounding desktop. [Read the Organic Glass and wallpaper engineering record](GLASS-WALLPAPER-HISTORY.md).

## Heterogeneous execution and capability extension

The Organic OS workstation preserves September 2026 research into Intel-to-NVIDIA shared-RAM compute pipelines, parallel Kokoro neural-network branches, packed 16-bit Vulkan storage and remote Android Mali execution, together with cross-architecture ATL workers and real Android service callbacks. These experiments illuminate the wider principles of Jellyfish without conflating earlier mechanisms with its later Android worker isolation. See [heterogeneous computing history](HETEROGENEOUS-COMPUTING-HISTORY.md) and the [Parallax Computing architectural vision](PARALLAX-COMPUTING.md).

## From Linux integration to Android-native execution

By December, Jellyfish had expanded these principles into native Android workload management. The recorded tests demonstrate real OS-enforced worker boundaries, independent execution and state recovery. Concurrent Redis workloads illustrate that these capabilities extend beyond a simple startup demonstration.

Jellyfish's half-container philosophy brings together:

- **Dependency independence:** provide a compatible environment for each component instead of forcing every component to share one library configuration.
- **Execution independence:** maintain distinct workload identities, state and lifecycles.
- **Controlled cooperation:** design authorized access to services, hardware and other components into the wider architecture.
- **Incremental evolution:** bring newer components into an existing system without unnecessarily replacing the rest of that system.

The historical Linux examples demonstrate dependency, process, display and service separation. The Android tests demonstrate OS-enforced workload isolation for the tested profiles. These are related engineering milestones, not a claim that every historical example used the same kernel namespace mechanism or the present Jellyfish code. The dates describe surviving records and milestones, not a claim about the earliest invention date.

## Acknowledgments

This is an independent engineering journey directed by Shane Collins with AI-assisted development. Thank you to the developers of Sunshine, Apollo, Moonlight, KDE Plasma, Qt, Boost, NVIDIA technologies, Android, Redis, Moby, ChatGPT and Codex, and the wider open-source community. The work of integrating, adapting and testing their technologies is an important part of the OrganicOS development story.

[OrganicOS overview](../README.md) · [Development timeline](DEVELOPMENT-HISTORY.md) · [Jellyfish engineering milestones](DEVELOPMENT-STATUS.md#jellyfish--the-native-half-container-architecture) · [Visual gallery](gallery/README.md)

This public history summarizes engineering outcomes. Private implementation files, raw device records and system configuration remain private. See [Licensing](LICENSING.md) for software rights and distribution information.
