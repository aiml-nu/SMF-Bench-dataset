---
type: Model
title: maximum distortion energy criterion
description: Von Mises criterion stating yielding occurs when the distortion (shape-change) energy density reaches the value from a uniaxial tensile test.
tags: []
sources:
- id: R0038
  resource: /references/R0038.md
  title: Slides on Yield Criteria
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Von Mises criterion stating yielding occurs when the distortion (shape-change) energy density reaches the value from a uniaxial tensile test.

# Key facts

- Yielding is predicted when the distortion energy density is below its tensile-test critical value, which equals sigma_L squared divided by 6G, with G the shear modulus.[^R0038]
- The von Mises equivalent stress is the square root of one half of the sum of squared differences between principal stresses; yielding when it is below sigma_L.[^R0038]
- For a plane stress state with lambda2 equal to zero, the von Mises equivalent stress reduces to the square root of T_zz squared plus three times the square of the shear stress magnitude tau_T, where tau_T squared equals T_xz squared plus T_yz squared.[^R0038]
- In principal stress space the von Mises yield surface in the lambda1-lambda3 plane is an ellipse, passing through plus or minus sigma_L on each axis.[^R0038]

# Equations

- $\sigma_{id}^{(M)}=\sqrt{\frac{1}{2}\left[(\lambda_1-\lambda_2)^2+(\lambda_2-\lambda_3)^2+(\lambda_3-\lambda_1)^2\right]}$ — von Mises equivalent stress from principal stresses lambda_i; yielding when below sigma_L[^R0038]
- $\sigma_{id}^{(M)}=\sqrt{T_{zz}^2+3\tau_T^2}$ — von Mises equivalent stress for lambda2=0 with normal stress T_zz and shear magnitude tau_T[^R0038]
- $\tau_T^2=T_{xz}^2+T_{yz}^2$ — combined transverse shear stress squared from shear components T_xz and T_yz[^R0038]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [maximum elastic energy criterion](/plasticity/maximum-elastic-energy-criterion.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [yield stress](/plasticity/yield-stress.md)

[^R0038]: Slides on Yield Criteria (2018), p. 14
