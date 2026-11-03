---
type: Model
title: non-associated flow rule
description: A flow rule in which the plastic strain increment is normal to a plastic potential surface that differs from the yield surface, letting yielding and plastic flow direction be described independently.
tags:
- plasticity
- flow rule
- plastic potential
- anisotropy
- yield function
- sheet metal
aliases:
- associated and non-associated flow rule
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0046
  resource: /references/R0046.md
  title: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule
- id: R0048
  resource: /references/R0048.md
  title: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0324
  resource: /references/R0324.md
  title: Stress Update Algorithm for Non-Associated Flow Metal Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
In a non-associated flow rule the plastic strain increment is normal to a plastic potential surface that differs from the yield surface, so the flow direction is not forced to be normal to yield. The yield function and plastic potential are described by separate functions, allowing yielding and plastic flow to be controlled independently. The formulation is the counterpart of the associated flow rule, where the potential equals the yield function.[^R0043][^R0048][^R0324]

# Key facts

### Formulation and anisotropy
- The yield function and plastic potential are described by independent anisotropic parameters, so flow is not forced normal to the yield surface.[^R0048]
- Separating the plastic potential from the yield function simplifies the formulation while allowing stress anisotropy (from the yield function) and deformation anisotropy (from the plastic potential) to be described independently.[^R0048]
- Using separate, simpler functions for potential and yield can describe anisotropy with fewer parameters.[^R0046]
- For the Hill48 model under non-associated flow, the plastic potential is calibrated with directional R-values and the yield function with directional yield stresses.[^R0048]
- Stoughton pioneered the use of the non-associated flow rule in sheet metal forming.[^R0048]
- The associated flow rule has the plastic potential identical to the yield function. It satisfies Drucker's stability postulate but needs many parameters to describe both anisotropies accurately.[^R0046]
- The associated form cannot model zero dilatancy together with pressure-sensitive yield.[^R0324]
- Non-associated flow was motivated by experiments showing linear dependence of yield stress on hydrostatic pressure in metals.[^R0324]
- For DC06 steel with Hill-type anisotropy, a potential calibrated from strain ratios with yield stress from directional stresses can improve simulated Lankford coefficients and yield stresses together.[^R0324]
- Hill'48 potential with associated yield gives good strain ratios but poor directional yield stresses; a stress-based yield function gives accurate yield stresses but poor strain ratios.[^R0324]

### Stability and numerical issues
- Non-associated models can produce negative plastic work under some conditions; a plastic potential that is linear homogeneous in stress guarantees positive plastic work.[^R0048]
- Stability requires the denominator in the tangent modulus expressions to be positive, which holds when the product of the yield and potential gradients with the elastic stiffness is positive.[^R0046]
- Non-associated models give an unsymmetric material stiffness matrix that must be fully stored, increasing FE computation time compared with associated models.[^R0048]
- For the associated rule the plastic potential coincides with the yield function; for non-associated flow the potential is solved separately, often as a smoothed version of the yield function.[^R0077]
- Plastic multiplier lambda is nonnegative, Fy is nonpositive and lambda Fy equals zero (Kuhn-Tucker conditions), so plastic flow occurs only when Fy equals zero.[^R0077]

### Application
- Non-associated flow is used for geotechnical materials.[^R0043]
- A phenomenological study suggests a non-associated flow rule should be introduced for Mg sheet modelling.[^R0131]

# Equations
- $d\varepsilon^p_{ij}=d\lambda\,\partial g/\partial\sigma_{ij}$: plastic strain increment, where $d\varepsilon^p_{ij}$ is the plastic strain increment, $d\lambda$ the plastic multiplier, $g$ the plastic potential and $\sigma_{ij}$ the Cauchy stress.[^R0043]
- $d\varepsilon^p = \frac{\partial g}{\partial \sigma}\,d\lambda$: same flow rule written with a Lagrange multiplier $d\lambda$.[^R0046]
- $d\varepsilon^p = d\lambda\,\partial g(\sigma)/\partial\sigma$: flow rule where $g=f$ gives the associated case.[^R0048]
- $\dot{\varepsilon}^p=\lambda\,\partial Q_p/\partial\sigma$: plastic strain rate, where $\lambda$ is the plastic multiplier and $Q_p$ the plastic potential.[^R0077]

# Practical guidance
- Calibrate the plastic potential with directional R-values (strain ratios) and the yield function with directional yield stresses, as with Hill48.[^R0048][^R0324]
- Account for the unsymmetric stiffness matrix when budgeting FE computation time.[^R0048]
- Use a plastic potential that is linear homogeneous in stress to guarantee positive plastic work.[^R0048]

# Related concepts

- [associated flow rule](/plasticity/associated-flow-rule.md)
- [plastic potential](/plasticity/plastic-potential.md)
- [yield function](/plasticity/yield-function.md)
- [plastic potential function](/plasticity/plastic-potential-function.md)
- [hill48 yield criterion](/plasticity/hill48-yield-criterion.md)
- [r-value](/plasticity/r-value.md)
- [springback](/springback_residual/springback.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [lankford parameter](/plasticity/lankford-parameter.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [hill 1948 yield criterion](/plasticity/hill-1948-yield-criterion.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 35, 37, 38
[^R0046]: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule (2019), p. 2, 8, 9, 17, 18
[^R0048]: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis (2025), p. 2, 3, 4, 14, 15, 18
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 307, 308
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 94, 95
[^R0324]: Stress Update Algorithm for Non-Associated Flow Metal Plasticity (2012), p. 1, 4
