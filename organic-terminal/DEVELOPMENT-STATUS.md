# Organic Terminal — engineering milestones and development status

**December 15, 2026 | Active development**

The project is building an Android-native engineering platform capable of bringing native execution, application compatibility, local AI and device integration into one workspace.

## Demonstrated progress

| Area | Development achievement |
| --- | --- |
| Native terminal | ARM64 native shell, development build and passing PTY smoke tests. |
| Jellyfish | Native worker isolation demonstrated on the device; independent state, denied cross-worker access, lifecycle independence and checkpoint restoration. |
| Ephyra | Existing native preview responds to the Docker client; native workload and durable recovery fixture passed. |
| Enderby | ARM64 standalone and Moby build, 20 ART parser/session tests, 9 Moby contract tests and genuine image integrity verification. |
| WATM | Notepad and game execution demonstrations used to exercise Windows compatibility and presentation integration on Android. |
| Organic Darwin | Restricted Mach-O interpreter experiment and ARM64 shell. |
| AI and input | Local model response, speech and keyboard/assistant integration demonstrations. |
| Build and release tooling | Local SDK, signing, package inventory and release preparation. |

## Jellyfish — isolation and execution

Jellyfish is an Android-native execution architecture designed to manage workloads independently and support their lifecycle and recovery. Its purpose is not limited to reproducing a conventional Docker installation.

A recorded disposable device test passed with two native workers running under distinct Android identities. Cross-worker access was denied; each had independent native state; one worker continued after the other stopped; and a restarted worker restored its checkpoint. A separate native workload and recovery fixture also passed. These are meaningful milestones in Android-native workload management.

The demonstrated isolation applies to the tested worker configuration. The separate native KV fixture was not Android-isolated. Broader workload compatibility, general container interoperability and production deployment are further engineering work; these do not erase the isolation already demonstrated.

## Next development objectives

Extend the native runtime toward more long-running workloads, broader executable compatibility, persistent storage, service coordination and Enderby integration with Moby. Continue refining AI orchestration, mobile development tools and the unified interface.

## Developer preview

The initial public preview will be a selected portion of the wider development environment. For the scope of distribution, third-party rights and release review, see [Licensing](LICENSING.md). For the complete development story and screenshots, see [Development history](DEVELOPMENT-HISTORY.md) and the [Visual development gallery](gallery/README.md).
