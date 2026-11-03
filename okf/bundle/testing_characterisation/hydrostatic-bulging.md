---
type: Test Method
title: hydrostatic bulging
description: Hydrostatic bulging is a biaxial test and forming operation in which a clamped sheet is stretched by uniform fluid pressure through a circular die aperture.
tags:
- hydrostatic bulging
- bulge test
- biaxial stretching
- ductility test
- sheet metal
- stress-strain
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hydrostatic bulging is the biaxial stretching of a sheet clamped over a die aperture by uniform fluid pressure. It is used both as a bulge test to obtain biaxial stress-strain behaviour and ductility, and as a forming operation. The sheet is typically a circular diaphragm bulged over a circular die [^R0572].

# Key facts

### Test capability
- The bulge test gives a wider range of pre-instability strain than simple tests [^R0456][^R0455].
- When strain is measured, it allows biaxial stress-strain characteristics to be obtained [^R0456].
- Stress is computed from the measured pole profile and thickness [^R0455].

### Modelling
- Rigid-plastic FEM results for hydrostatic bulging agree closely with elasto-plastic FEM after the first pressure step [^R0456].
- Initial condition errors vanish after small deformation, so the rigid-plastic and elasto-plastic results converge [^R0456].

# Equations
- External work increment for uniform pressure: $\delta W = p\,\delta V$, where $\delta W$ is the external work increment, $p$ is the fluid pressure, and $\delta V$ is the increment of the volume enclosed by the deformed sheet [^R0456].

# Practical guidance
- Measure the strain during the test so that biaxial stress-strain characteristics can be derived [^R0456].

# Related concepts

- [rigid-plastic finite element method](/process_design_simulation/rigid-plastic-finite-element-method.md)
- [biaxial stress](/formability_failure/biaxial-stress.md)
- [stress strain curve](/plasticity/stress-strain-curve.md)
- [hydroforming](/tooling_equipment/hydroforming.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 344
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 344, 345, 346, 347
[^R0572]: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 3, 4
