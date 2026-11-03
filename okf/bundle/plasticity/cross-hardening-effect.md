---
type: Phenomenon
title: cross-hardening effect
description: Cross hardening effect is the sudden stress overshoot observed when the loading direction changes orthogonally, relative to the monotonic curve in the new direction.
tags:
- cross hardening
- orthogonal loading
- strain path change
- shear stress
- microbands
- sheet metal
sources:
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The cross hardening effect is a sudden increase in stress when the loading direction changes orthogonally to the previous direction. After an orthogonal strain path change from plane strain tension to simple shear, the shear stress overshoots the monotonic shear curve. Microbands are assumed to be the key mechanism activating this effect. [^R0302]

# Key facts

### Overshoot in orthogonal shear test
- In an orthogonal test on DC06 with elastic unloading after tension at 12 % equivalent plastic strain, the shear stress overshoots the monotonic simple shear curve by about 35 MPa. [^R0302]
- After the overshoot, the shear stress stays roughly constant until it meets the monotonic shear curve at an equivalent plastic strain of about 0.26, then hardening follows the regular path. [^R0302]

### Test artefacts
- Stress relaxation of the test machine during the unloading interval adds about 1.5 % extra plastic strain and a stress drop of about 40 MPa. [^R0302]

### General occurrence and mechanism
- In orthogonal two-stage tests, a characteristic sudden increase in stress in the new loading direction is observed, higher than for proportional loading. [^R0302]
- Microbands are assumed to be the key mechanism activating the cross hardening effect in orthogonal tests. [^R0302]

# Practical guidance
- Account for the stress relaxation of the test machine during unloading intervals, since it adds extra plastic strain and reduces the measured stress. [^R0302]

# Related concepts

- [strain path change](/hardening_microstructure/strain-path-change.md)
- [elastic unloading](/springback_residual/elastic-unloading.md)
- [twente biaxial tester](/testing_characterisation/twente-biaxial-tester.md)
- [microbands](/hardening_microstructure/microbands.md)
- [strain path dependency](/plasticity/strain-path-dependency.md)

[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 21, 29, 34, 66, 67
