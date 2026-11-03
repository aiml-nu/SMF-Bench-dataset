---
type: Phenomenon
title: yield surface distortion
description: Change in shape of the subsequent yield surface after prestraining, typically from a von Mises circle to an egg-like form under non-proportional loading, which alters subsequent flow stress.
tags:
- yield surface
- distortion
- non-proportional loading
- kinematic hardening
- flow stress
- anisotropy
sources:
- id: R0095
  resource: /references/R0095.md
  title: On the distortion of yield surface under complex loading paths in sheet metal forming
- id: R0097
  resource: /references/R0097.md
  title: A plasticity model with yield surface distortion for non proportional loading
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Yield surface distortion is the change in shape of the subsequent yield surface after prestraining along a loading path, from a von Mises hypersphere to an egg-like shape. It is observed experimentally as a corner at the front and a flat zone at the rear of the surface under non-proportional loading. It matters for flow stress only along non-proportional paths, because proportional loading keeps deviatoric stresses collinear.[^R0095][^R0097]

# Key facts

### Modelling
- Distortion can be modelled by replacing the usual deviatoric stress with a distorted deviatoric stress, which gives an egg-shaped yield surface as kinematic hardening evolves.[^R0095]
- In the proposed model, distortion parameters control the distortional ratio and the cross size of subsequent yield surfaces separately.[^R0095]

### Experimental observations
- Experimental yield surfaces after non-proportional loading often show a corner at the front end along the loading direction and a flat zone at the rear.[^R0097]
- Classical von Mises based models predict a circular surface and deviate significantly from experimental surfaces for non-proportional paths.[^R0097]

### Effects on flow stress and damage
- Yield surface distortion reduces the flow stress in subsequent loading, which lowers the damage potential and delays fracture.[^R0095]
- In AL7020 after 16 percent pre-tension, the measured subsequent shear yield stress was 197 MPa, while the simulation without distortion gave 220 MPa.[^R0095]

### Conditions
- For proportional loading the exact shape of the yield surface does not matter, because all deviatoric stresses remain collinear; distortion affects only non-proportional paths.[^R0097]
- Distortion becomes important on non-proportional paths because the flow direction follows the surface normal.[^R0097]

# Practical guidance
- Use a distorted yield surface model rather than a von Mises based model when the loading path is non-proportional, since the classical model deviates significantly from experiments.[^R0097]

# Related concepts

- [non proportional loading](/plasticity/non-proportional-loading.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [ductile damage](/formability_failure/ductile-damage.md)
- [mixed hardening](/hardening_microstructure/mixed-hardening.md)
- [hardening stagnation](/hardening_microstructure/hardening-stagnation.md)
- [yield surface](/plasticity/yield-surface.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [back stress](/hardening_microstructure/back-stress.md)
- [egg-shaped yield surface](/plasticity/egg-shaped-yield-surface.md)

[^R0095]: On the distortion of yield surface under complex loading paths in sheet metal forming (2014), p. 1, 2, 4, 5
[^R0097]: A plasticity model with yield surface distortion for non proportional loading (2001), p. 1, 2, 7
