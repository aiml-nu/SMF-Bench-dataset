---
type: Model
title: huber mises yield criterion
description: The Huber-Mises yield criterion is the classical J2 plasticity criterion for isotropic materials with equal tensile and compressive yield stresses, with a cylindrical yield surface that ignores hydrostatic stress.
tags:
- yield criterion
- j2
- isotropic plasticity
- von mises
- yield surface
aliases:
- Huber-Mises yield criterion
sources:
- id: R0049
  resource: /references/R0049.md
  title: Some applications of Burzynski yield condition in metal plasticity
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Huber-Mises criterion is the classical J2 yield criterion for isotropic materials with equal yield stresses in tension and compression. It gives a cylindrical yield surface and ignores hydrostatic stress. It was well established and experimentally confirmed in the 1920s. [^R0049]

# Key facts
- Classical J2 yield criterion for isotropic materials with equal tensile and compressive yield stresses. [^R0049]
- Yield surface is cylindrical and the criterion ignores hydrostatic stress. [^R0049]
- Stress ratio change in the neck stabilizes straining; this stabilizing effect is connected with the Huber-Mises criterion and does not appear under the Tresca condition. [^R0456]

### Comparison with other models
- In notched specimen simulations, using k = 1.0 (Huber-Mises behaviour) overshot the real load response of the material. [^R0049]
- For Inconel 718 non-proportional tests, Huber-Mises predictions were less consistent with experiment than the paraboloid Burzynski model. [^R0049]

# Equations
- $k = 1.0$ denotes Huber-Mises behaviour in the notched specimen simulations referenced in the notes. [^R0049]

# Related concepts

- [burzynski yield condition](/plasticity/burzynski-yield-condition.md)
- [strength differential effect](/plasticity/strength-differential-effect.md)
- [stress ratio](/plasticity/stress-ratio.md)
- [yield locus](/plasticity/yield-locus.md)

[^R0049]: Some applications of Burzynski yield condition in metal plasticity (2011), p. 1, 2, 4, 7
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 224
