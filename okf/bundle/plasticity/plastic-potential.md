---
type: Model
title: plastic potential
description: A homogeneous, convex scalar function whose gradient gives the direction of the plastic strain increment, which may be defined separately from the yield function.
tags:
- plasticity
- flow rule
- plastic potential
- r-value
- limit analysis
- constitutive modelling
sources:
- id: R0046
  resource: /references/R0046.md
  title: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0108
  resource: /references/R0108.md
  title: 'On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The plastic potential is a homogeneous, convex scalar function g(σ) whose gradient gives the direction of the plastic strain increment. It may be defined separately from the yield function. It is derived from the principle of maximum plastic dissipation and governs the flow of rigid-plastic materials, and it is used to build the kinematic limit analysis. In generalized standard materials, its gradients give the evolution equations of inelastic variables.

# Key facts

### Definition and role
- The plastic potential is a homogeneous function g(σ) whose gradient gives the direction of the plastic strain increment, and it may be defined separately from the yield function [^R0046]
- The kinematic formulation uses a plastic potential derived from the principle of maximum plastic dissipation [^R0051]
- In generalized standard materials it is a convex scalar function whose gradients give the evolution equations of inelastic variables [^R0051]

### Rigid-plastic materials
- A rigid-plastic material has no complementary energy function, so a force-based static approach like the elastic case is not available and a separate static bound is needed [^R0051]

### Calibration
- For Q&P 980 steel the plastic potential was held stationary because measured r-values stayed almost constant with plastic work, and was calibrated using seven r-values and the rolling-direction yield stress [^R0046]
- For niobium sheet the plastic potential evolved with plastic work and was calibrated every 10 MPa of plastic work from five r-values and the rolling-direction yield stress [^R0046]

### Hardening forms
- A quadratic plastic potential of the form (N:A:N)^2/2 for dynamic hardening yields an evolution equation that converges to a bounded stress space [^R0108]

# Equations
- Plastic potential surface of order n: $g(\sigma) - \sigma_{pot}^n = 0$, where $g(\sigma)$ is the plastic potential function of the stress tensor $\sigma$ and $\sigma_{pot}$ is the effective stress [^R0046]
- Quadratic form for dynamic hardening: $(N:A:N)^2/2$, where $N$ is the normal direction tensor and $A$ is the hardening tensor [^R0108]

# Related concepts

- [non-associated flow rule](/plasticity/non-associated-flow-rule.md)
- [r-value](/plasticity/r-value.md)
- [yield function](/plasticity/yield-function.md)
- [upper bound theorem](/process_design_simulation/upper-bound-theorem.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [generalized standard material](/plasticity/generalized-standard-material.md)
- [dynamic hardening](/hardening_microstructure/dynamic-hardening.md)

[^R0046]: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule (2019), p. 8, 11, 13, 14
[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 204, 205
[^R0108]: On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework (2014), p. 9, 11
