---
type: Property
title: limit load
description: The collapse load multiplier of a rigid-plastic body, bracketed from above and below by limit analysis bounds.
tags:
- limit load
- limit analysis
- rigid-plastic
- collapse multiplier
- upper bound
- lower bound
sources:
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The limit load is the collapse load multiplier of a rigid-plastic structure or body. Upper and lower bounds on this multiplier bracket the true value, and the exact limit load is obtained when the two bounds coincide. In adaptive finite element analysis, the mean of the bounds serves as the estimate of the limit load. [^R0051]

# Key facts

### Bounds and estimation
- Upper and lower bounds on the collapse load multiplier bracket the true limit load; when both bounds coincide the exact limit load is obtained. [^R0051]
- In the adaptive finite element approach, the predictor taken as the mean of upper and lower bound is used as the estimate of the limit load, with bound gap and deviation used to judge accuracy. [^R0051]

### Test case and model limitations
- For the fixed-ends beam test case, the theoretical pure-bending collapse multiplier is 16Mp/L^2 and the finite element bounds converge toward it with refinement. [^R0051]
- Pure-bending theory neglects axial and shear internal forces, so theoretical limit multipliers can deviate from finite element results; the finite element model inherently includes these effects. [^R0051]

### Frame behaviour
- For the L-shaped frame, axial forces shift neutral axes at hinges, but collapse is still controlled by flexure. [^R0051]

# Equations
- Predictor at refinement step i: $p_i = \frac{\bar{y}_H + \bar{y}_h}{2}$, where $p_i$ is the predictor, $\bar{y}_H$ is the upper bound load multiplier and $\bar{y}_h$ is the lower bound load multiplier at step $i$. [^R0051]
- Theoretical collapse multiplier for the fixed-ends beam from pure bending: $\lambda_{t}=\frac{16 M_p}{L^2}$, where $\lambda_t$ is the multiplier, $M_p$ is the plastic moment and $L$ is the span. [^R0051]

# Practical guidance
- Use the mean of the upper and lower bound multipliers as the limit load estimate, and use the bound gap and deviation to judge its accuracy. [^R0051]

# Related concepts

- [upper bound theorem](/process_design_simulation/upper-bound-theorem.md)
- [lower bound theorem](/process_design_simulation/lower-bound-theorem.md)
- [bound gap](/testing_characterisation/bound-gap.md)
- [adaptive refinement](/process_design_simulation/adaptive-refinement.md)
- [plastic moment](/plasticity/plastic-moment.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 144, 145, 156, 200, 201, 202, 211
