---
type: Phenomenon
title: plane strain bending
description: Bending of a wide sheet in which constraint keeps the strain along the bend axis at zero, so the bend is treated as plane strain with raised flow stress.
tags:
- plane strain
- bending
- flow stress
- sheet metal
- necking
- anticlastic curvature
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0508
  resource: /references/R0508.md
  title: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels
- id: R0563
  resource: /references/R0563.md
  title: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plane strain bending describes straight-line bending of a wide sheet, where flat adjacent sheet constrains the strain parallel to the bend axis to zero. Under this condition the flow stress is raised by a factor of 2/sqrt(3) relative to uniaxial flow stress. Tight radius bends produce strong through-thickness gradients that inhibit necking and move fracture initiation to the convex surface.

# Key facts

### Strain state
- In plane strain bending the strain along the bend axis is zero, so beta = 0 and alpha = 1/2 for an isotropic sheet [^R0412]
- Flat sheet on either side of the bend constrains the bend to plane strain, so the strain parallel to the bend axis is zero [^R0563]
- Under plane strain the effective strain equals sqrt(3)/2 times the major strain epsilon_1 [^R0412]

### Stress and flow stress
- The plane strain flow stress S equals 2/sqrt(3) times the uniaxial flow stress, about 1.155 times the uniaxial flow stress [^R0412][^R0563]
- Under plane strain with von Mises yield, the uniaxial strain is sqrt(3)/2 times the effective strain [^R0563]

### Tight radius and fracture
- A sharp bend radius creates severe through-thickness stress and strain gradients: the inner concave layer is in plane strain compression and the outer convex surface in plane strain tension [^R0508]
- Necking is inhibited in tight radius bending, so fracture initiates at or just below the convex surface under proportional plane stress loading [^R0508]
- Bend severity is expressed as the ratio of sheet thickness to punch radius, t/Rp; the study covered t/Rp from 0.5 to 8 [^R0508]

### Edge effects
- Near free edges the stress state is approximately uniaxial, causing the edges to curl (anticlastic curvature) [^R0563]

# Equations
- Plane strain flow stress: $S=\frac{2}{\sqrt{3}}\sigma_f$, where $S$ is the plane strain flow stress and $\sigma_f$ the uniaxial flow stress [^R0412]
- Plane strain bending stress: $\sigma_1 = \frac{2}{\sqrt{3}}\sigma_f = S$, where $\sigma_1$ is the bending stress and $S$ the plane strain flow stress [^R0563]
- Plane strain elastic modulus: $E'=\frac{E}{1-\nu^2}$, where $E'$ is the plane strain modulus, $E$ Young's modulus and $\nu$ Poisson's ratio [^R0412]

# Practical guidance
- Use the plane strain flow stress $S$, not the uniaxial flow stress, when estimating bending stress for a wide sheet bent under flat-sheet constraint [^R0412][^R0563]

# Related concepts

- [flow stress](/plasticity/flow-stress.md)
- [young's modulus](/plasticity/young-s-modulus.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [plane strain fracture strain](/formability_failure/plane-strain-fracture-strain.md)
- [bend severity](/formability_failure/bend-severity.md)
- [vda 238-100 tight radius bend test](/testing_characterisation/vda-238-100-tight-radius-bend-test.md)
- [necking](/formability_failure/necking.md)
- [plane strain flow stress](/plasticity/plane-strain-flow-stress.md)
- [bending strain](/plasticity/bending-strain.md)
- [anticlastic curvature](/springback_residual/anticlastic-curvature.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 195, 196, 197, 202
[^R0508]: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels (2023), p. 2, 20
[^R0563]: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2, 3
