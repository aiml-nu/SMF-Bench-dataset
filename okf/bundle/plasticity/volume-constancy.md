---
type: Equation
title: volume constancy
description: Plastic deformation of nonporous metals occurs at approximately constant volume, so the sum of true (natural) principal strain increments is zero.
tags:
- volume constancy
- plastic deformation
- incompressibility
- principal strains
- sheet metal forming
aliases:
- constant volume condition
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0559
  resource: /references/R0559.md
  title: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plastic deformation of nonporous metals keeps the volume approximately constant. As a result, the sum of the principal strain increments (equivalently the sum of true strains) is zero, so material displaced by a die must flow out in the lateral directions. This condition is the basis for relating thickness strain to in-plane strains.

# Key facts

### Volume displacement and lateral flow
- Constancy of volume means the volume displaced downward by the upper die equals the total volume flow in the lateral directions during plastic deformation [^R0317]
- Because volume is conserved, the cross-sectional area of a tensile specimen decreases as it is stretched [^R0317]

### Magnitude of volume change
- Volume of nonporous metals is approximately constant during plastic deformation; in tension volume slightly increases due to pore growth and in compression slightly decreases due to pore closure [^R0317]
- In strip drawing of an aluminium alloy the density decreased by less than 0.5%, so volume constancy holds approximately [^R0317]

### Strain consequences
- For plastic deformation with no volume change, the sum of the principal strain increments is zero [^R0412]
- The thickness strain is set by the in-plane strains because the strain increments sum to zero [^R0412]
- For constant volume deformation the strain state is governed by only two independent strains in plane stress [^R0559]
- Integrating the strain increments shows the constant volume condition also holds for true (natural) strains [^R0559]

# Equations
- Volume constancy in terms of true strains: $\ln\frac{V}{V_0}=\varepsilon_x+\varepsilon_y+\varepsilon_z=0$, where $V$ is current volume, $V_0$ initial volume, and $\varepsilon_x,\varepsilon_y,\varepsilon_z$ true strains in x, y, z [^R0317]
- Incremental form: $d\varepsilon_1 + d\varepsilon_2 + d\varepsilon_3 = 0$, where $d\varepsilon_1$, $d\varepsilon_2$, $d\varepsilon_3$ are principal strain increments along length, width and thickness [^R0412][^R0559]
- Area-height relation: $A_0h_0=Ah$, where $A_0$ and $h_0$ are initial area and height and $A$ and $h$ are current area and height [^R0317]

# Related concepts

- [true strain](/plasticity/true-strain.md)
- [plane stress](/plasticity/plane-stress.md)
- [homogeneous slab compression](/plasticity/homogeneous-slab-compression.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [effective strain](/plasticity/effective-strain.md)
- [plastic strain ratio](/plasticity/anisotropy-coefficient-r.md)
- [principal strain increments](/plasticity/principal-strain-increments.md)
- [strain ratio beta](/formability_failure/strain-ratio-beta.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 75, 101, 102, 107, 113
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 39, 75, 78
[^R0559]: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2, 4
