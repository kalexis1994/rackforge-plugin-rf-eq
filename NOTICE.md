# Notices

RF-EQ is an independent RackForge plugin implemented in Rust and distributed
under GPL-3.0-only.

It implements a parametric equaliser from first principles: second-order
sections designed with the public-domain formulae of the Audio EQ Cookbook,
run in the transposed direct form II, with a one-pole ramp under each
setting. These are textbook signal-processing constructions.

Third-party code: the plugin depends on `rackforge-plugin-sdk` (MIT OR
Apache-2.0) and on `libm` (MIT/Apache-2.0).

The PLAY panel bundles Barlow Semi Condensed Medium and SemiBold by the Barlow Project Authors under the SIL Open Font License 1.1. The license is included in `web/fonts/OFL-BarlowSemiCondensed.txt` in the plugin package.
