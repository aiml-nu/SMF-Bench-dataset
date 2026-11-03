---
type: Model
title: consistency condition
description: The consistency condition requires the stress state to remain on the yield surface during plastic loading, so the rate of the yield function is zero and the stress increment is tied to the hardening slope.
tags:
- plasticity
- yield surface
- hardening
- consistency
- flow rule
sources:
- id: R0322
  resource: /references/R0322.md
  title: 'Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1)'
- id: R0324
  resource: /references/R0324.md
  title: Stress Update Algorithm for Non-Associated Flow Metal Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The consistency condition expresses the requirement that the stress point remains on the yield surface during plastic loading. Because the stress stays on the surface, the time rate of the yield function is zero. This links the stress increment to the effective plastic strain increment through the hardening modulus. [^R0322][^R0324]

# Key facts
- During plastic loading the stress point remains on the yield surface, so the time rate of the yield function is zero. [^R0322]
- During plastic deformation the stress state must stay on the yield surface, which gives a relation between the stress increment and the effective plastic strain increment through the hardening modulus. [^R0324]
- $H'$ is the slope of the uniaxial stress versus plastic strain curve, and it enters the consistency relation. [^R0322]

# Equations
- Consistency relation: $\dot f = \frac{\partial f}{\partial\sigma}:\overset{\nabla}{\sigma}-H'\dot{\bar\varepsilon}^p=0$, where $\dot f$ is the rate of the yield function, $\frac{\partial f}{\partial\sigma}$ is the yield function gradient, $\overset{\nabla}{\sigma}$ is the stress rate, $H'$ is the hardening slope, and $\dot{\bar\varepsilon}^p$ is the effective plastic strain rate. [^R0322]
- Consistency condition in incremental form: $m\, d\sigma = H\, d\varepsilon^p$, where $m$ is the yield function gradient, $d\sigma$ is the stress increment, $d\varepsilon^p$ is the effective plastic strain increment, and $H$ is the derivative of the hardening function with respect to effective plastic strain. [^R0324]

# Related concepts

- [associated flow rule](/plasticity/associated-flow-rule.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [implicit stress update algorithm](/process_design_simulation/implicit-stress-update-algorithm.md)

[^R0322]: Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1) (2010), p. 23
[^R0324]: Stress Update Algorithm for Non-Associated Flow Metal Plasticity (2012), p. 3
