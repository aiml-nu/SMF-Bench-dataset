---
type: Model
title: membrane stress
description: Membrane stress is the in-plane stress carried by the mid-surface of a thin sheet or shell, which drives most deformation in stretching, drawing and bulging.
tags:
- membrane stress
- sheet metal
- bulging
- stretching
- thin shell
- forming mechanics
sources:
- id: R0566
  resource: /references/R0566.md
  title: 9 Stretching circular shells - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0573
  resource: /references/R0573.md
  title: Introduction - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Membrane stress refers to stresses approximated as acting in the mid-surface of a thin shell or in the plane of a sheet. In bulging, these stresses relate applied pressure, curvature and thickness. In most forming processes, membrane stresses rather than direct contact stresses with tooling cause the deformation.

# Key facts

### Bulging
- At the pole of a bulged sheet the meridional and hoop stresses are equal and the through-thickness stress is zero. [^R0566]
- For a spherical membrane under pressure the stress equals p times radius of curvature divided by twice the thickness. [^R0566]

### Role in forming
- In most sheet forming processes deformation results from membrane forces in the sheet rather than from direct contact stresses between sheet and tooling. [^R0573]

# Equations
- $\sigma_\phi = \sigma_\theta = \frac{p\rho}{2t}$ gives the membrane stress at the pole of a spherical bulge, where $\sigma_\phi$ is the meridional stress, $\sigma_\theta$ is the hoop stress, $p$ is the pressure, $\rho$ is the radius of curvature and $t$ is the current thickness. [^R0566]

# Related concepts

- [hydrostatic bulging test](/testing_characterisation/hydrostatic-bulging-test.md)
- [effective stress](/plasticity/effective-stress.md)
- [stretching](/plasticity/stretching.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)

[^R0566]: 9 Stretching circular shells - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1
[^R0573]: Introduction - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 3, 4, 7
