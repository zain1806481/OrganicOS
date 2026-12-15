# Jellyfish licensing and release audit — 2026-12-14

## Results

- 19 original manifest entries match local SHA-256 and publicly served bytes; 19/19 verified.
- 30 unit tests passed (6 broker, 24 OCI). This does not establish full runtime isolation or security.
- Targeted credential-pattern scan of 19 source entries returned no hits. This is not a comprehensive security or secret-history audit.
- 13 broker/OCI files have no explicit file-level attribution/license headers. Ownership and human-authorship evidence not established.
- CLI credits SharkWire for the holographic palette/phase approach; provenance/license not yet found in searched project directories.
- Four Android host Java excerpts and one upstream notice are present. Preserve existing applicable GPLv3 and exception terms. No alternative commercial rights established.
- Python import inventory found standard-library modules and local modules; Java imports Android SDK, Java and org.json. This is not a full SBOM, license scan of transitive dependencies, or complete build audit.
- The inspected local source directories did not expose Git metadata. Preserve development notes, backups and source history; lack of local Git metadata is not proof of independent authorship.
- Full Cortex, Moby/containerd trees, binaries and complete host source are not part of the published preview.
- Public preview sits in a repository with an MIT root license; prior applicable permissions are unaffected. Existing forks and copies cannot be reliably recalled.

## Owner decision and gate

The owner selected a noncommercial community / paid commercial licensing model for future rights-cleared code, superseding the earlier prospective GPL/community decision. See [LICENSING.md](LICENSING.md). Zero files are currently certified for the restricted commercial track. Hold further proprietary source publication until rights, compatibility, full corresponding source obligations, patent implications and commercial terms are resolved. No blanket relicensing of existing files was performed.

This is an engineering audit, not a legal opinion, independent security assessment, or proof of ownership.
