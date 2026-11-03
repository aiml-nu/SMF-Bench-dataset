---
type: Model
title: mohr-coulomb criterion
description: Mohr-Coulomb criterion is a linear failure criterion for soils and frictional materials in which shear strength depends on cohesion and friction angle, reducing to Tresca when the friction angle is zero.
tags:
- yield criterion
- mohr-coulomb
- soil mechanics
- frictional materials
- failure envelope
- cohesion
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
The Mohr-Coulomb criterion is an isotropic failure criterion for soils and frictional materials in which failure occurs when the shear stress on a plane exceeds the cohesive resistance plus the friction arising from the normal stress on that plane [^R0100]. It is expressed through a linear failure envelope in terms of cohesion and angle of internal friction, and in principal stress space it forms a hexagonal pyramid [^R0077][^R0100]. It is an extension of the Tresca approach that adds normal-stress dependence [^R0100].

# Key facts

### Material constants and relation to Tresca
- Uses two material constants, cohesion and angle of internal friction, whereas Tresca uses a single yield shear stress [^R0100].
- When the angle of internal friction is zero, the criterion reduces to Tresca, so the critical shear stress no longer depends on normal stress [^R0100].
- Without friction (phi = 0) the criterion reduces to Tresca with k = c [^R0077].

### Failure condition
- Failure criterion: tau = sigma tan(phi) + c, relating shear and normal stress on a plane [^R0077].
- Failure occurs when shear stress on a plane exceeds cohesive resistance plus friction from the normal stress on that plane [^R0100].

### Principal stress form and geometry
- In three-dimensional principal stress space the criterion is a hexagonal pyramid [^R0100].
- The cohesion and friction angle relate to tensile and compressive strengths through sin(phi) = (sigma_cs - sigma_ts)/(sigma_cs + sigma_ts) and a corresponding expression for c [^R0077].

### Limitations
- Does not account for the intermediate principal stress, which can lead to inaccurate failure predictions even when it is zero [^R0100].
- Includes hydrostatic pressure dependence and creates singularities at the corners of the yield surface, causing numerical difficulties [^R0077].

# Equations
- $\tau = \sigma \tan\phi + c$, where $\tau$ is shear stress, $\sigma$ is normal stress on the plane, $c$ is cohesion, and $\phi$ is the friction angle [^R0077].
- $\tau_{max} = c + \sigma_{max}\tan\varphi$, the linear failure envelope, where $\sigma_{max}$ is the normal stress on the plane and $\varphi$ is the friction angle [^R0100].
- $(\sigma_1 - \sigma_3) = (\sigma_1 + \sigma_3)\sin\varphi + 2c\cos\varphi$, the principal stress form, where $\sigma_1$ and $\sigma_3$ are the maximum and minimum principal stresses [^R0100].
- $g(\sigma) = \frac{(\sigma_{p1} - \sigma_{p3})/2}{c\cos\varphi} + \frac{(\sigma_{p1} + \sigma_{p3})\sin\varphi/2}{c\cos\varphi} - 1$, the failure function with $\sigma_{p1} \ge \sigma_{p3}$ the principal stresses, $c$ cohesion, and $\varphi$ the friction angle [^R0077].

# Related concepts

- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [drucker-prager criterion](/plasticity/drucker-prager-criterion.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 289, 290, 365
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 97, 98
