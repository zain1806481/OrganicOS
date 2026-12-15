# Jellyfish licensing and provenance — review status

The developer preview is not a new blanket licensing grant or a transfer of ownership. The parent repository contains an MIT license; the Android host excerpts also retain the GPLv3-only notice from the Termux-derived host source. Any rights already granted under applicable licenses remain unaffected by this notice.

| Scope | Evidence | Review status |
| --- | --- | --- |
| broker/ and oci/ | No file-level copyright or SPDX headers found in the source snapshot | Confirm ownership and applicable licensing before any new grant |
| cli/jellyfish | Source credits SharkWire for the holographic palette/phase approach | Confirm provenance and whether any third-party code or licensing obligations apply |
| android-host/ | Existing Termux-derived GPLv3-only license notice; upstream exceptions referenced there | Confirm file-specific provenance and satisfy applicable GPL/notice requirements before further distribution |
| Moby, containerd, full Cortex stack and binaries | Not included in this preview | Separate review required |

No new Apache-2.0 grant or patent license has been added. Do not interpret this notice as withdrawing prior permissions, overriding the parent MIT license, or changing upstream licenses. Any separate future licensing of owner-controlled code requires an explicit decision by its rights holder. Further source or binary publication should wait for provenance and licensing review.

This is an engineering inventory, not a legal determination.

## Owner decision, 2026-12-14

GPL-3.0-only plus separately negotiated commercial licensing is now the selected policy for future rights-cleared Jellyfish releases. See [LICENSING.md](LICENSING.md). File-level designation remains blocked on provenance and rights verification; previously granted permissions remain intact.
