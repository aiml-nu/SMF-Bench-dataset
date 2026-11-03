---
type: Property
title: principal stress
description: Principal stresses are the normal stresses acting on planes where shear stress vanishes, with sigma_1 the algebraically largest and sigma_3 the smallest.
tags:
- stress
- principal stress
- plane stress
- mohr circle
- von mises
- failure envelope
sources:
- id: R0061
  resource: /references/R0061.md
  title: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment
- id: R0066
  resource: /references/R0066.md
  title: Equivalent Stress (Solid Mechanics I - Understanding the Physics)
- id: R0128
  resource: /references/R0128.md
  title: 'Mechanical Performance: States of Stress (Unit 4)'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Principal stresses are the normal stresses acting on principal planes, where shear stress is zero. For any general stress state there is one and only one coordinate orientation in which all shear stress components vanish. By convention sigma_1 is the algebraically greatest principal stress and sigma_3 the algebraically smallest.[^R0128][^R0317]

# Key facts

### Definition and count
- Principal planes carry no shear stress; the normal stresses on them are the principal stresses.[^R0128][^R0317]
- Two principal stresses exist in plane stress and three in general 3D stress.[^R0128]

### Ordering convention
- sigma_1 is the largest and sigma_3 the smallest principal stress.[^R0128][^R0317]

### Relation to shear
- The maximum shear stress occurs at an angle halfway between the maximum and minimum normal stresses.[^R0128]
- Normal and shear stress vary sinusoidally with period 180 degrees.[^R0128]

### Use in the knowledge base
- Failure envelopes are plotted in two-dimensional principal stress space with axes sigma_1 and sigma_2.[^R0061]
- In the case study, experimental stresses were standardized to 125 MPa for sigma_1 and 75 MPa for sigma_2.[^R0061]
- Von Mises stress is best explained using principal stresses, where it depends on the three differences between principal stresses.[^R0066]

# Equations
- Principal stresses in plane stress: $\sigma_{1,2}=\frac{1}{2}(\sigma_x+\sigma_y)\pm\frac{1}{2}\left[(\sigma_x-\sigma_y)^2+4\tau_{xy}^2\right]^{1/2}$, where $\sigma_x$, $\sigma_y$ are normal stresses and $\tau_{xy}$ is the shear stress in the xy plane.[^R0317]
- Orientation of principal planes relative to the x axis: $\tan 2\phi=\frac{2\tau_{xy}}{\sigma_x-\sigma_y}$, where $\phi$ is the angle from the x axis.[^R0317]

# Practical guidance
- Plot failure envelopes in the (sigma_1, sigma_2) principal stress plane.[^R0061]

# Related concepts

- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [plane stress](/plasticity/plane-stress.md)
- [christensen criterion](/formability_failure/christensen-criterion.md)
- [von mises stress](/plasticity/von-mises-stress.md)
- [hydrostatic stress](/plasticity/hydrostatic-stress.md)
- [stress tensor](/plasticity/stress-tensor.md)
- [mohr circle](/plasticity/mohr-circle.md)

[^R0061]: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment (2025), p. 2, 11, 15
[^R0066]: Equivalent Stress (Solid Mechanics I - Understanding the Physics) (2019), p. 4
[^R0128]: Mechanical Performance: States of Stress (Unit 4) (), p. 22, 23
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 67, 68
