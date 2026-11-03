---
type: Model
title: drucker-prager criterion
description: Drucker-Prager criterion is a pressure-sensitive, smooth conical approximation of Mohr-Coulomb expressed in the stress invariants I1 and J2.
tags:
- yield criterion
- drucker-prager
- mohr-coulomb
- pressure-sensitive
- stress invariants
- plasticity
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Drucker-Prager criterion is a pressure-sensitive isotropic yield model that approximates the Mohr-Coulomb criterion by a smooth cone in stress space. It is expressed through the stress invariants I1 and J2 and neglects the influence of the third deviatoric invariant J3 on the cross-section. Its yield strength grows with hydrostatic pressure.[^R0100][^R0077]

# Key facts

### Pressure dependence and applicability
- The criterion explicitly includes the influence of mean (hydrostatic) stress on shear resistance, making it suitable for soils, concrete and rocks.[^R0100]
- It gives a conical yield surface in principal stress space, and yield strength increases with hydrostatic pressure.[^R0100]
- It tends to overestimate strength for general stress states, particularly in triaxial extension, and is only accurate over a limited hydrostatic stress range.[^R0100]

### Relation to Mohr-Coulomb
- It approximates Mohr-Coulomb by a cone in stress space that depends on I1, J2 and the parameters alpha and k.[^R0077]
- It neglects the influence of J3 on the yield surface cross-section, approximating Mohr-Coulomb by a smooth function of I1 and J2.[^R0077]
- Its smooth surface avoids the numerical difficulties of the sharp corners of Mohr-Coulomb, which helps finite element computation.[^R0100]
- With alpha = 0 the criterion reduces to the von Mises criterion, so it is called the extended von Mises criterion.[^R0077]

# Equations
- Yield function: $\sqrt{J_2}+\alpha I_1-k=0$, where $I_1$ is the first stress invariant, $J_2$ the second deviatoric stress invariant, and $\alpha$ and $k$ are material constants fitted to Mohr-Coulomb with friction angle $\phi$ and cohesion $c$.[^R0077][^R0100]
- Failure function: $g(\sigma)=\sqrt{J_2}+\alpha I_1/k-1$, with $J_2$, $I_1$, $\alpha$ and $k$ as above.[^R0077]

# Practical guidance
- Because the sources note limited accuracy for triaxial extension and a restricted hydrostatic stress range, check the stress state and pressure range before applying the criterion.[^R0100]

# Related concepts

- [mohr-coulomb criterion](/plasticity/mohr-coulomb-criterion.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 291, 365, 366
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 101, 102
