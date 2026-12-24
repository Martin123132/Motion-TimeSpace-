# December 2026 evidence catalogue

[Read the results](../../../docs/status/STATUS-2026-12-24.md) · [Clock investigation through Stage 300](clock/REPORT.md) · [Previous release](../20261126/README.md)

The main research continued from the November 26 publication through the December 9 wave-shear test. Two November 26 stages finished after the previous release. The separate December 24 clock report is a reviewed summary, not a release of the underlying workspace.

## Find a calculation

| Date | Stages | Starting points |
|---|---:|---|
| [26 November](catalogue/20261126.md) | 2 | Photon exchange and ordinary-matter work |
| [27 November](catalogue/20261127.md) | 25 | Wave and gravity constraints, reserved energy forecasts, redshift drift and calibration |
| [8 December](catalogue/20261208.md) | 12 | Energy, current, continuous evolution and expansion damping |
| [9 December](catalogue/20261209.md) | 7 | Frozen scale, forward gravity tests, ordinary response and wave shear |

[All 46 stages](stages.csv) · [Inclusion counts and exclusion](release.json) · [Checksum index](ROOT-SHA256.csv)

The 46 main stages have 1,450 inventory records: 729 byte-identical originals, 38 labelled reading copies and 683 entries retained locally. The inventory includes each stage’s seal and the products identified by its checksums, including 154 further entries traced through nested records. The fourth-window transfer folder from 8 December lacked a complete stage seal and is excluded. No earlier release was replaced.

Each stage has a results page, an inventory and an evidence archive. Use the named archive member when a link points to a ZIP. An inventory row records the source digest, which record pinned it, its disposition and, where published, the public digest. Public reading copies remap local links or mark unavailable targets. Large arrays, operational records, raw source material and material outside the release scope remain local. Included scripts document the calculations; some depend on local arrays and original directory layouts. A complete simulation rerun is not implied.

## Recheck the public files

From a checkout containing this release, run `python tools/verify_release_20261224.py --rev HEAD` with Python 3.10+ and Git. Omit `--rev HEAD` to check the extracted working files instead. The [checker](../../../tools/verify_release_20261224.py) uses the standard library. It checks the complete directory tree, file digests, inventory counts and each named archive member, not a browser listing.

It also recomputes the z = 0.5 gap and overlap, the weighted distance for fixed best-fit shapes with free scale, the reserved energy errors from signed complex components, and the final gravity decisions including their numerical margins. It checks the reported radio threshold against its table. It does not refit the training data, run the wave solver or verify a physical theory. The separate clock report is checked for file integrity only by this public tool.
