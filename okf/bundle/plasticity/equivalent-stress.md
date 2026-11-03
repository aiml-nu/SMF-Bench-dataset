---
type: Property
title: equivalent stress
description: Equivalent stress is a scalar stress measure that represents a multiaxial stress state so it can be compared against a uniaxial limit or yield threshold.
tags:
- equivalent stress
- von mises
- yield criterion
- tresca
- stress state
- ductile failure
sources:
- id: R0038
  resource: /references/R0038.md
  title: Slides on Yield Criteria
- id: R0066
  resource: /references/R0066.md
  title: Equivalent Stress (Solid Mechanics I - Understanding the Physics)
- id: R0072
  resource: /references/R0072.md
  title: 'Supplemental Material: Extraction of Equivalent Stress Versus Equivalent Plastic Strain Curve of Necking Material in Tensile Test Without Assuming Constitutive Model'
- id: R0301
  resource: /references/R0301.md
  title: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Because the full stress tensor cannot be compared directly between stress states, a scalar equivalent (ideal) stress is used. It is the normal stress that, in a tensile test, would induce an equivalent internal stress state under the adopted failure criterion. Its main use is as a single indicator of yielding or failure, which is widely applied to ductile materials. [^R0038][^R0066]

# Key facts

### Purpose and interpretation
- A stress state is fully described by a 3x3 tensor with nine components, which would need nine contour plots to visualise; an equivalent stress reduces this to one plot. [^R0066]
- Equivalent stress serves as a scalar indicator of material failure or yielding, and is widely used for ductile materials. [^R0066]
- It reduces to the axial stress in an ideal uniaxial tensile specimen. [^R0072]

### Criterion-specific definitions
- Tresca: the equivalent stress is lambda1 minus lambda3, the difference between the largest and smallest principal stresses. [^R0038]
- von Mises (J2 plasticity): the equivalent stress is computed from the deviatoric stress tensor, equivalently from the principal stresses; it is also called von Mises stress or effective stress. [^R0072]

### Stress path effects
- In one reported comparison, the Shear path had the lowest maximum equivalent stress (180 MPa) and the lowest ratcheting. The Square path reached about 206 MPa but ratcheted more than the Uniaxial path at 250 MPa maximum, indicating that average equivalent stress matters beyond the peak value. [^R0301]

# Equations
- Tresca equivalent stress: $\sigma_{eq} = \lambda_1 - \lambda_3$, where $\lambda_1$ and $\lambda_3$ are the largest and smallest principal stresses. [^R0038]
- von Mises equivalent stress: $\bar{\sigma}=\sqrt{\tfrac{3}{2}\sigma_{ij}'\sigma_{ij}'}=\sqrt{\tfrac{1}{2}[(\sigma_1-\sigma_2)^2-(\sigma_2-\sigma_3)^2-(\sigma_3-\sigma_1)^2]}$, where $\sigma_{ij}'$ are the deviatoric stress components and $\sigma_1,\sigma_2,\sigma_3$ are the principal stresses. [^R0072]

# Practical guidance
- Use the equivalent stress as a single contour or threshold to judge material status instead of comparing full stress tensors. [^R0066]
- Consider average equivalent stress along a stress path, not only the maximum, when assessing ratcheting. [^R0301]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [safety factor](/plasticity/safety-factor.md)
- [tangential stress criterion](/plasticity/tangential-stress-criterion.md)
- [von mises stress](/plasticity/von-mises-stress.md)
- [yield](/economics_sustainability/yield.md)
- [equivalent plastic strain](/plasticity/equivalent-plastic-strain.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [equivalent-plastic stress strain curve](/hardening_microstructure/equivalent-plastic-stress-strain-curve.md)
- [stress path](/hardening_microstructure/stress-path.md)
- [strain ratcheting](/hardening_microstructure/strain-ratcheting.md)

[^R0038]: Slides on Yield Criteria (2018), p. 9
[^R0066]: Equivalent Stress (Solid Mechanics I - Understanding the Physics) (2019), p. 2, 11
[^R0072]: Supplemental Material: Extraction of Equivalent Stress Versus Equivalent Plastic Strain Curve of Necking Material in Tensile Test Without Assuming Constitutive Model (2024), p. 1, 2
[^R0301]: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks (2025), p. 9
