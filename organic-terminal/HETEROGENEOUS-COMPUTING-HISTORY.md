# OrganicOS — heterogeneous computing and cross-device engineering

**Shane Collins · Engineering evidence reviewed December 15, 2026**

The Organic OS workstation contains a substantial September–December 2026 development program connecting older GPUs, independent software runtimes and physical Android devices. The work is particularly relevant to the cooperative execution and capability-extension principles of [Parallax Computing](PARALLAX-COMPUTING.md) and [Jellyfish](JELLYFISH-HISTORY.md).

## 1. Heterogeneous hardware and workload division

The December 15 inspection identified an Intel Core i5-3470 four-core processor, an NVIDIA Quadro P620 (2 GiB VRAM) and a Quadro K620 (2 GiB VRAM). Historical experiments also identify its Intel HD Graphics 2500 onboard GPU. The onboard GPU was not enumerated as an available render device during the December inspection; its experimental results below come from September records.

The P620 and K620 were both visible in live NVIDIA diagnostics, with 924 MiB and 1,654 MiB allocated respectively at one inspection. Compute-process enumeration showed a Vulkan llama-server and media playback processes on the P620; a Vulkan llama-server and Python compute workloads on the K620. The separate CPU, Intel/Onn, K620, Kokoro, Voxtype and remote node services were active at inspection time. The service states establish independent running processes, not simultaneous proof of every historical hardware path.

### Older GPU inference — September 19

The preserved K620 research uses an independent CUDA 11 / CTranslate2 3.24 / faster-whisper 1.1.1 compatibility environment, without requiring replacement of the host driver.

| Model | K620 GPU mean | CPU mean |
| --- | ---: | ---: |
| Whisper tiny.en | 0.159 s | 0.467 s |
| Whisper base.en | 0.282 s | 0.686 s |

Warm paired tests used four synthetic fixtures and two measured repeats, excluding startup/model loading. GPU FP32 and CPU INT8 profiles are different precision configurations. The broader test records preserve noise-only errors and other limitations rather than implying universal transcription accuracy.

September 12 Intel research also includes a full-model Whisper tiny.en OpenCL backend, grouped matrix-vector work and numerical comparison tests. The preserved adaptive-context JARVIS experiment reduced a 4.18-second command's processing time from 0.722 s to 0.198 s while retaining the baseline recognized text on that fixture. These are separate experimental configurations, not combined performance claims.

### Mixed GPU workload routing — September 20

Three alternating test pairs compared Kokoro and dictation sharing the K620 against Kokoro on the K620 and dictation on Intel.

| Measured metric | Both on K620 | K620 + Intel |
| --- | ---: | ---: |
| Kokoro first audio | 2.230 s | 1.738 s |
| Kokoro total generation | 5.551 s | 5.063 s |
| Mean dictation response | 0.591 s | 1.900 s |
| Mixed-batch elapsed | 5.552 s | 5.064 s |
| Combined process CPU-seconds | 1.733 | 1.363 |

The split reduced measured first-audio latency by 22.1%, batch time by 8.8% and combined measured CPU time by 21.3%, but increased dictation latency. Both models remained resident. These are different speech model profiles and a limited fixture, not an unconditional performance improvement or proof of pooled GPU memory.

## 2. Intel-to-NVIDIA shared-memory computation — September 20

The preserved GPU bridge performs a real producer-consumer computation across Intel HD 2500 and NVIDIA K620. Intel OpenCL writes a tagged FP32 pattern into host-backed memory. Explicit completion and map/unmap ownership make data available to a separate CUDA process, which registers the shared RAM, transfers the data to K620 VRAM and computes the next operation. Completion events govern buffer reuse. Two disjoint slots allow overlapping production and consumption.

The recorded final benchmark verified **384 handoffs and 127,795,200 FP32 output values exactly**.

| Buffer | Serial batch median | Two-slot median | Overlapped payload rate |
| --- | ---: | ---: | ---: |
| 16 KiB | 15.84 ms | 12.17 ms | 20.5 MiB/s |
| 64 KiB | 9.93 ms | 11.76 ms | 85.0 MiB/s |
| 1 MiB | 35.57 ms | 25.29 ms | 632.6 MiB/s |
| 4 MiB | 120.71 ms | 68.74 ms | 931.0 MiB/s |

The largest tested batch showed 43.1% lower elapsed time with overlap. Small-buffer overhead can reverse the gain. These are synthetic pipeline measurements, not raw bus bandwidth. The implementation uses shared system RAM and explicit PCIe transfer; it is not direct GPU peer-to-peer access, pooled VRAM or demonstrated internal driver zero-copy.

## 3. Splitting a neural network across GPU architectures

September 20 Kokoro experiments moved the TextEncoder linear operation, recurrent layers and later a complete TextEncoder branch onto Intel OpenCL while the K620 executed other model stages.

For the preserved 173-token concurrent branch test, Intel completed in a median 253.12 ms while the CUDA prefix completed in 314.10 ms. The compute join was 314.17 ms. Feature comparison against CUDA passed with a maximum absolute error of 1.185e-6.

This establishes real parallel execution of separate neural-network branches. The integrated audio experiment subsequently exposed an intermittent material waveform error. Investigation narrowed the fault to upstream Intel features and tested explicit operation synchronization. Two fresh workers completed 128/128 feature checks successfully after that change. Full hybrid audio qualification and deployment remained separate; the production K620 synthesis service was unchanged.

## 4. Cooperative Vulkan capability extension — September 22–26

Nebula Onn Vulkan Glue combines two execution strategies to address missing native 16-bit storage support on the older Intel GPU:

- Mesa HASVK supplies the Intel Vulkan path. A custom shader packs two unsigned 16-bit values into one 32-bit storage word, providing an emulated storage layout without requiring native 16-bit storage shader support.
- A separate Android node provides native 16-bit storage buffers and remote SPIR-V shader dispatch on its Mali GPU, with an ARM CPU coordinating the service. The Onn storage bridge and ggml experiments connect the capabilities through explicit interfaces.

The September 22 local records report successful packed-storage shader execution and successful remote shader dispatch. Preserved September 23 inference logs show an Intel Vulkan generation rate of about 0.87 tokens/s and an observed prompt processing rate of 21.21 tokens/s in one run. Other model experiments encountered Vulkan DeviceLost errors. The records distinguish successful local inference and remote storage/dispatch experiments from full integration of every required remote ggml operation.

December 15: the Intel/Onn service was active and its health endpoint returned HTTP 200. This is a service health check, not a fresh demonstration that the onboard Intel GPU is currently active or that every remote operation is integrated.

The architectural result is more precise than saying the hardware was given an entirely new instruction set: existing Vulkan driver support, emulated data layouts and externally provided capabilities were combined to expand usable execution paths.

## 5. Android execution, presentation and system services

| Date | Development evidence |
| --- | --- |
| September 10 | Android Translation Layer architecture investigation, ART/Bionic and Native Bridge source tracing. |
| September 19 | Recorded working Waydroid Organic session using classic Binder on the selected Omarchy kernel. |
| September 21 | Cheetah OpenCL/ggml experimental backend, with numerical agreement between a CPU matrix operation and Intel GPU implementation. |
| September 27 | Recorded native Linux ATL application coordinating Android ARM32 and ARM64 NDK workers under QEMU user-mode execution on x86-64. |
| September 27 | ATL Window local Weston fork, independent display socket, process lifetime and app-data directory. Nine headless test suites, 157 subtests passed; documented Shattered Pixel Dungeon menu rendering. |
| September 28 | Input Nebula standalone application with separately managed device and input processes. |
| October 4 | ATL system-service bridge with selected Android framework services; separate Onn Pro native compute node demonstration. |
| October 8 | Cortex Triad controller/reasoner/guard shadow-mode prototype and initial native C++ arbitration contract. |
| October 10 | Independent Rust/GTK/WebKitGTK Codex Nebula shell research. |

### Cross-architecture proof — September 27

The stored hybrid-result record reports success for both worker ABIs. A native Linux ATL application requests a test computation, the worker executes on the PC through QEMU, and a callback queries real PackageManager metadata on the connected Android device.

| Worker | Pointer width | Correct sum | Service version code | Elapsed |
| --- | ---: | ---: | ---: | ---: |
| ARM32 | 32 | 8,589,934,607 | 9 | 808 ms |
| ARM64 | 64 | 8,589,934,607 | 9 | 764 ms |

Both workers returned the expected combined result of 8,589,934,616. These recorded times include the test's service callback and are not general ISA performance comparisons. This is a bounded cross-device proof, not universal ARM APK compatibility or arbitrary Binder forwarding.

The October 4 Onn Pro record separately describes a statically linked ARM64 worker executing directly on the physical Android device and obtaining PackageManager information through a local callback. It is a defined demonstration operation, not an unrestricted distributed compute engine.

## 6. Android TV as an additional computing form factor

September 26 records describe the Onn 4K (2021) Android 10 device, its rooted environment, ARM64 Alpine userspace, USB-connected storage and separate host/device services.

The December 15 read-only device check confirmed:

- USB Android connection and authorized root identity (UID 0), with SELinux Enforcing.
- ARM32 Android userspace and a kernel configured with ARM64 and compatibility support.
- Binder devices, cgroups and FUSE support; conventional kernel namespaces are not enabled in this kernel.
- Existing host-backed SSHFS mounts visible under Android and the separate Linux userspace directory.
- Active host storage, mount-maintenance and node services.

Two different storage designs are documented: a 10 GiB-budget file API and a 5 GiB logical ext4-backed filesystem made available through the USB transport. The latter is an ordinary mounted remote filesystem, not additional physical RAM, an Android adopted-storage partition or proof of compatibility with all databases.

This hardware shows why independent execution and cooperative capability extension matter. Root can remove certain permission barriers, but it cannot supply missing kernel functionality or make every ABI automatically compatible. Jellyfish's alternative Android worker boundary work is documented separately; no Jellyfish engine installation on the Onn was established in this inspection.

The related [Cockpit and Nebula history](COCKPIT-NEBULA-HISTORY.md) examines the actual agent frontends, management packages, project memory, application integration and local inference services built around these compute environments.

## 7. Relationship to the wider OrganicOS architecture

The September research connects with earlier NovaCore work: Qt 5/Qt 6 dependency separation, Apollo and Moonlight, Kokoro/Orca, Wyoming, independent native services, Organic Glass and wallpaper application environments. December Android development extends the pattern with native shell tooling, Jellyfish fixed-profile worker isolation, Redis recovery, Enderby and compatibility experiments.

These components address different technical layers; they should not all be described as one already-deployed runtime. Together they provide concrete foundations for a proposed architecture where devices and runtimes retain independent identities while contributing computing capabilities through controlled interfaces.

## Evidence register

The following records were inspected on the Organic OS machine; the public record preserves summarized evidence rather than copying private artifacts.

| Local project | Evidence inspected |
| --- | --- |
| k620-inference | RESULTS.md, historical benchmark inventory |
| faster-whisper-intel | tuning/RESULTS.md |
| intel-full-gpu | README.md, numerical and speech test summaries |
| kokoro-gpu-lab | GPU-SHARING.md, gpu-bridge/README.md, intel-encoder/README.md, hybrid-audio/README.md, result artifact metadata |
| nebula-onn-vkglue | README.md, packed-storage shader, source/build inventory |
| nebula-build | Intel/Onn launch configuration, selected inference log metrics, Cortex Triad README |
| atl-hybrid-proof | README.md, saved hybrid-result.json |
| atl-window | README-ATL.md |
| kernel-organic / atl-system-bridge | Dated implementation and verification records |
| onn-capability-lab / onn-pro-node | Root, storage, device and compute research records |
| Organic Nexus | Local integration artifacts and active gateway service |

Recorded SHA-256 for the preserved September 27 hybrid result: `8fba383fb9809d2b40a066c5352d84e93558ee487a994a5230a496eb02b87e8b`.

The December inspection did not rerun historical GPU benchmarks, modify firmware, change services, start guests or publish private source, models, device identifiers, credentials or endpoint addresses. Windows 11 development history has not yet been inspected in this review.

## Acknowledgments

Thank you to the upstream Linux, Android/AOSP, Mesa, Intel, NVIDIA, QEMU, Khronos, OpenCL, Vulkan, CUDA, PyTorch, ggml/llama.cpp, OpenVINO, Whisper/faster-whisper, CTranslate2, Kokoro, Alpine, Waydroid, ATL, Weston, Magisk and SSHFS communities and contributors. The OrganicOS integration, original experiments and architecture are led by Shane Collins with AI-assisted engineering.

[Parallax Computing](PARALLAX-COMPUTING.md) · [Jellyfish history](JELLYFISH-HISTORY.md) · [Development history](DEVELOPMENT-HISTORY.md) · [OrganicOS home](../README.md)
