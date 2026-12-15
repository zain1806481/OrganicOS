# Jellyfish Native Engine — developer preview 0.1.0

An OrganicOS research runtime for Android ARM64. Jellyfish is independent of
Project Enderby (the separate proposed Moby upstream backend).

## Architecture

Native CLI -> same-UID Unix ingress -> Android Binder broker -> isolated Android
worker. The OCI image reader verifies content-addressed data; pulling an image
does not authorize its execution. A separately approved, APK-packaged static
ARM64 ELF can run inside the isolated worker. Ephyra owns workload execution;
Cortex is the separately evolving supervision and orchestration layer.

## Verified on the development phone

- Live Jellyfish broker returned ONLINE, fixed native KV profile.
- Docker client contacted the existing Ephyra v0.39 native-preview server.
- 6 broker-policy tests and 24 OCI image parser/extraction tests passed on
  2026-12-14. These are contract tests, not full security qualification.
- Historical v141 engineering notes record static one-shot hello-world native
  execution and a separate Docker CLI compatibility-adapter execution. Raw
  device qualification receipts are not included in this snapshot.
- Production Docker and Redis were not replaced for this release.

## Source map

- cli/: Android-native Jellyfish shell.
- broker/: authenticated ingress, lifecycle, policy and contract tests.
- oci/: image ingestion, execution preparation, native runner and unit tests.
- android-host/: host-side integration source excerpts, not a complete APK.
- SOURCE-MANIFEST.json: exact source hashes and sizes.

## Run the included unit tests

    cd broker
    python3 -m unittest discover -p 'test_*.py'
    cd ../oci
    python3 -m unittest discover -p 'test_*.py'

The CLI expects the Organic Terminal environment and installed Android broker.
The snapshot is not a standalone APK or turnkey Docker installation. The
Android integration requires its matching host manifest, native libraries,
resource packaging and release signing; those full build inputs are not
included. Do not point an unqualified runtime at production workloads.

## Current limitations

Fixed trusted KV profile; restricted, signed static one-shot ARM64 execution;
no claim of full OCI conformance, arbitrary image support, dynamic ELF/rootfs
compatibility, cgroup guarantees, production isolation or automatic recovery
of running workloads. The existing trusted Redis preview is not proof of
isolated general-purpose Redis execution. The full Cortex orchestration,
Moby/containerd changes, complete host build and device receipts remain to be
reviewed before distribution. No private runtime state, registry credentials,
signing material, prebuilt binaries or third-party dependency trees are included.

## Licensing and contribution

Jellyfish has adopted a prospective noncommercial source-available / paid commercial licensing policy for future rights-cleared components. See [LICENSING.md](LICENSING.md). The current preview retains existing applicable permissions; no retroactive relicensing or blanket commercial grant is intended. No further proprietary source release is authorized until review is complete.

The parent OrganicOS repository has an MIT license. The Android host files
are integration excerpts from the GPLv3-only Termux-derived source tree;
see android-host/LICENSE.md for its existing license notice. This snapshot does
not relicense third-party code. Full dependency provenance and license
compliance review remains open. Treat this as a source preview, not a complete
redistributable binary release. Report defects with reproducible tests and
avoid posting private runtime data.
