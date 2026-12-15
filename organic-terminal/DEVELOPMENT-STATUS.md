# Organic Terminal — engineering milestones and development status

**December 15, 2026 | Active development**

The project is building an Android-native engineering platform capable of bringing native execution, application compatibility, local AI and device integration into one workspace.

## Demonstrated progress

| Area | Development achievement |
| --- | --- |
| Native terminal | ARM64 native shell, development build and passing PTY smoke tests. |
| Jellyfish | Android-native half-container architecture; OS-enforced worker isolation, independent state, lifecycle independence and checkpoint restoration demonstrated on the device. |
| Ephyra | Native execution and lifecycle management through the Docker CLI, including two concurrent Redis 8.12.2 workloads with independent data and successful recovery. |
| Enderby | ARM64 standalone and Moby build, 20 ART parser/session tests, 9 Moby contract tests and genuine image integrity verification. |
| WATM | Notepad and game execution demonstrations used to exercise Windows compatibility and presentation integration on Android. |
| Organic Darwin | Restricted Mach-O interpreter experiment and ARM64 shell. |
| AI and input | Local model response, speech and keyboard/assistant integration demonstrations. |
| Build and release tooling | Local SDK, signing, package inventory and release preparation. |

## Jellyfish — the native half-container architecture

Jellyfish is Shane Collins's Android-native execution architecture, described by its creator as a **half-container**. Its central idea is to isolate workloads where independence matters while preserving intentionally authorized communication with the surrounding operating environment. The design aims to make access to host services, hardware and other cooperating components an integral part of workload orchestration, rather than treating integration as an afterthought. Isolation and communication are complementary design goals.

The [dated history of Jellyfish](JELLYFISH-HISTORY.md) records earlier Linux applications of these principles: Apollo service boundaries, version-specific dependencies and Qt 5/Qt 6 desktop integration on NovaCore.

### Isolation accomplished on Android

Recorded device tests on December 14 demonstrated native workers running simultaneously under distinct Android-assigned identities, with SELinux enforcement and denied access to peer memory, file descriptors, signals and parent private files. The fixed-profile test passed ten boundary checks per worker, including network socket restrictions and memory growth limits. Independent workload state, lifecycle independence and checkpoint restoration also passed.

### Redis execution and recovery

Two independent Redis 8.12.2 workloads were created and started using the actual Docker CLI through the Jellyfish/Ephyra integration. Each maintained its own database contents. Stop, restart and checkpoint restoration succeeded, unapproved commands were rejected, and a subsequent durable recovery test passed. The existing Redis service continued operating throughout these tests.

These results establish working Android-native isolation and useful workload execution for the demonstrated profiles. Jellyfish is being developed on its own architectural terms; Docker CLI interoperability is a separate integration objective. The half-container design's broader controlled hardware and service access is a development direction, rather than a claim that every external capability has already been tested.

Further engineering includes broader workload support, writable storage boundaries, resource scheduling and unauthorized-client testing. These are distinct from the isolation already accomplished.

## Next development objectives

Extend the native runtime toward more long-running workloads, broader executable compatibility, persistent storage, service coordination and Enderby integration with Moby. Continue refining AI orchestration, mobile development tools and the unified interface.

## Developer preview

The initial public preview will be a selected portion of the wider development environment. For the scope of distribution, third-party rights and release review, see [Licensing](LICENSING.md). For the complete development story and screenshots, see [Development history](DEVELOPMENT-HISTORY.md) and the [Visual development gallery](gallery/README.md).
