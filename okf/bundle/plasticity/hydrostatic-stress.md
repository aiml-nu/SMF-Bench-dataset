---
type: Property
title: hydrostatic stress
description: Hydrostatic stress is the mean of the three principal stresses; it does not cause plastic yielding of an isotropic metal and contributes only to volume change.
tags:
- stress
- hydrostatic
- yielding
- deviatoric stress
- von mises
- plasticity
sources:
- id: R0038
  resource: /references/R0038.md
  title: Slides on Yield Criteria
- id: R0066
  resource: /references/R0066.md
  title: Equivalent Stress (Solid Mechanics I - Understanding the Physics)
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0559
  resource: /references/R0559.md
  title: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0567
  resource: /references/R0567.md
  title: Appendix A1 Yielding in three dimensional s - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hydrostatic stress is the average of the three principal stresses, the spherical or mean part of the stress tensor. It acts equally in all directions on an element. Its changes alter the magnitude of the principal stresses without changing their differences. It does not cause plastic yielding of an isotropic metal.

# Key facts

### Definition and sign
- Defined as the average of the three principal stresses, often written as -p and compressive in general [^R0412][^R0559]
- In solid mechanics compression is negative, so hydrostatic stress equals minus the fluid pressure [^R0559]
- Deviatoric stresses are obtained by subtracting hydrostatic stress from each principal stress [^R0576]

### Effect on yielding
- Hydrostatic stress does not affect the onset of yielding [^R0412][^R0317][^R0567]
- A state of stress that increases only its hydrostatic component will never reach the yield surface; the deviatoric stress must provide the contribution [^R0412]
- Bridgman's experiments at about 25000 atm showed that yielding of a metal is unaffected by either compressive or tensile hydrostatic stress [^R0038]
- Adding hydrostatic pressure only shifts Mohr's circles without changing their diameter, so yielding is unaffected [^R0317]
- Yield criteria can therefore be expressed using only deviatoric stresses [^R0567]

### Effect on deformation
- Hydrostatic stress does not contribute to deformation in constant-volume plastic deformation [^R0412][^R0576]
- Uniform pressure on all faces, such as a steel cube sinking in deep water, raises all principal stresses proportionally with depth while their differences stay constant, so von Mises stress stays the same [^R0066]
- Ductile failure is governed by the deviatoric stress state, since slip bands occur at 45 degrees where the tangential stress is maximum [^R0038]

### Geometry
- The hydrostatic axis is the line in principal stress space where all three principal stresses are equal; it corresponds to zero von Mises stress [^R0066]
- Stress states with equal principal stresses lie on the hydrostatic axis, which is equally inclined to the three principal stress axes [^R0567]

# Equations
- $\sigma_h=\frac{\sigma_1+\sigma_2+\sigma_3}{3}$, where $\sigma_h$ is the hydrostatic (mean) stress and $\sigma_1,\sigma_2,\sigma_3$ are the principal stresses [^R0412][^R0559][^R0576]
- $\sigma_m=\frac{\sigma_x+\sigma_y+\sigma_z}{3}$, where $\sigma_m$ is the mean stress and $\sigma_x,\sigma_y,\sigma_z$ are the normal stresses [^R0317]

# Practical guidance
- Use only the deviatoric stress components when evaluating yielding of metals, since the hydrostatic part does not influence it [^R0412][^R0567]

# Related concepts

- [deviatoric stress](/plasticity/deviatoric-stress.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [flow rule](/plasticity/levy-mises-flow-rule.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [tangential stress criterion](/plasticity/tangential-stress-criterion.md)
- [von mises stress](/plasticity/von-mises-stress.md)
- [equivalent stress](/plasticity/equivalent-stress.md)
- [principal stress](/plasticity/principal-stress.md)
- [yield locus](/plasticity/yield-locus.md)

[^R0038]: Slides on Yield Criteria (2018), p. 6
[^R0066]: Equivalent Stress (Solid Mechanics I - Understanding the Physics) (2019), p. 8, 9, 10
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 77, 78, 79
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 49, 59, 60
[^R0559]: 2 Sheet deformation processes - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 6, 7
[^R0567]: Appendix A1 Yielding in three dimensional s - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4
