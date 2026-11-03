---
type: Model
title: tangential stress criterion
description: The tangential (Tresca-Guest) stress criterion states yielding occurs when the maximum shear stress reaches a limit value, giving a hexagonal yield surface in plane stress.
tags:
- yield criterion
- tresca
- tangential stress
- plasticity
- sheet metal
- yield surface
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
The tangential stress criterion, also called the Tresca-Guest criterion, states that failure or yielding occurs when the maximum tangential (shear) stress reaches a limit value $\tau_L$ [^R0038]. The maximum tangential stress is half the difference between the largest and smallest principal stresses [^R0038]. In plane stress its yield surface is a hexagon in the $\lambda_1$-$\lambda_3$ plane [^R0038].

# Key facts

### Limit value
- The limit tangential stress equals half the tensile yield limit, determined from a tensile test where $\lambda_1 = \sigma_L$ and $\lambda_2 = \lambda_3 = 0$ [^R0038].

### Behaviour
- Under the Tresca criterion $\lambda_2$ is irrelevant, and hydrostatic stress has infinite resistance, also in tension [^R0038].
- In plane stress the Tresca yield surface is a hexagon in the $\lambda_1$-$\lambda_3$ plane with corners at plus and minus $\sigma_L$ [^R0038].

# Equations
- Maximum tangential stress: $\max \sigma_T = \frac{\lambda_1 - \lambda_3}{2} < \frac{\sigma_L}{2}$, where $\lambda_1$ is the largest principal stress, $\lambda_3$ the smallest principal stress, and $\sigma_L$ the uniaxial tensile yield limit [^R0038].
- Tresca yield condition: $\lambda_1 - \lambda_3 < \sigma_L$, where $\sigma_L$ is the uniaxial yield limit [^R0038].

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [stress strain curve](/plasticity/stress-strain-curve.md)
- [maximum principal stress criterion](/plasticity/maximum-principal-stress-criterion.md)
- [hydrostatic stress](/plasticity/hydrostatic-stress.md)

[^R0038]: Slides on Yield Criteria (2018), p. 7, 8
