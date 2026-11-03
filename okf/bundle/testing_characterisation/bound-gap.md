---
type: Property
title: bound gap
description: The bound gap is the difference between the upper and lower bounds of a collapse (load) multiplier, used to indicate solution accuracy and to drive adaptive mesh refinement.
tags:
- bound gap
- limit analysis
- upper bound
- lower bound
- adaptive refinement
- error estimate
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
The bound gap is the difference between the upper bound and the lower bound of the collapse multiplier. Because the true collapse value lies between these bounds, the gap encloses the true value and measures the accuracy of the solution. It can be split into positive element contributions, and those local contributions serve as the elemental indicator for adaptive mesh refinement [^R0051].

# Key facts

### Definition and role
- The total bound gap is the upper bound minus the lower bound of the collapse multiplier [^R0051].
- The gap is shown to be positive for each element, so it can be split into positive element contributions [^R0051].
- The elemental bound gap is the element's upper bound contribution minus its lower bound contribution, and its total equals the global gap between the two bounds [^R0051].
- The bound gap is used as the control parameter for adaptive refinement because the aim is to reach the collapse load within a prescribed precision [^R0051].
- The local elemental bound gap is used as the adaptivity control parameter [^R0051].
- The adaptive indicator in this method is based on a local bound gap contribution [^R0051].

### Behaviour under refinement
- The bound gap decreases as mesh refinement proceeds, whether uniform or adaptive, giving a measure of the error in the collapse multiplier at each step [^R0051][^R0051].
- For the square plate with hole (d/L=0.2), the gap fell from 0.1505 at step 0 to 0.0021 after four uniform refinement steps [^R0051].

### Adaptive refinement strategy
- Refining elements whose bound gap exceeds a fraction of the maximum elemental gap distributes the error more evenly across the domain [^R0051].

# Equations
- $S_i = \bar{y}_H - \bar{y}_h$: bound gap at refinement step $i$, upper bound minus lower bound [^R0051].
- $s=\gamma^H-\gamma^h$: total bound gap, with $\gamma^H$ the upper bound and $\gamma^h$ the lower bound of the collapse multiplier [^R0051].
- $g_e = \lambda^{U}_e - \lambda^{L}_e$: elemental bound gap, with $\lambda^{U}_e$ and $\lambda^{L}_e$ the element's upper and lower bound contributions [^R0051].
- $g_{\max}=\max_e g_e$: maximum elemental bound gap [^R0051].
- Refinement criterion $g_e > \kappa\, g_{\max}$: element $e$ is refined, where $\kappa$ is a user-chosen fraction between 0 and 1 [^R0051].

# Practical guidance
- Refine elements whose elemental bound gap exceeds $\kappa\, g_{\max}$, with $\kappa$ chosen between 0 and 1, to distribute the error more evenly [^R0051].

# Related concepts

- [adaptive mesh refinement](/process_design_simulation/adaptive-mesh-refinement.md)
- [upper bound theorem](/process_design_simulation/upper-bound-theorem.md)
- [lower bound theorem](/process_design_simulation/lower-bound-theorem.md)
- [limit load](/formability_failure/limit-load.md)
- [adaptive refinement](/process_design_simulation/adaptive-refinement.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 92, 93, 94, 128, 129, 130, 131, 133, 145, 168, 207, 208
