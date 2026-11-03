---
type: Model
title: limit analysis
description: Limit analysis predicts the collapse load of rigid-perfectly plastic or elastic-perfectly plastic bodies directly, bracketing it with kinematic upper and static lower bounds.
tags:
- limit analysis
- collapse load
- upper bound
- lower bound
- rigid-plastic
- plasticity
sources:
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Limit analysis is a theory for predicting the collapse load of a structure or body at impending collapse under a given set of boundary conditions, without following the full elastic-plastic response history. It typically assumes rigid-perfectly plastic or elastic-perfectly plastic material behaviour, which excludes work hardening. The collapse load is bracketed using upper and lower bound theorems, based on kinematically admissible velocity fields and equilibrated stress fields.

# Key facts

### Scope and assumptions
- Limit analysis focuses on a structure or body at impending collapse under a set of boundary conditions and typically assumes elastic-perfectly plastic or rigid-perfectly plastic material behaviour, ruling out work hardening [^R0051]
- Using limit analysis, a statement about the collapse load can be made without carrying out the full elastic-plastic response history, which passes through elastic, partially plastic and fully plastic stages [^R0051]
- Upper and lower bound theorems are better formulated under a rigid-plastic stress-strain assumption [^R0051]
- Results are only as valid as the match between the assumed and real material behaviour; real materials often show hardening or softening and may not follow the associated flow rule [^R0051]

### Bounds on the collapse load
- The collapse load multiplier is bracketed by a kinematic (upper bound) estimate from collapse velocity fields and a static (lower bound) estimate from equilibrated stress fields [^R0051]
- Limit analysis gives the collapse load from above using kinematically admissible trial velocity fields, and the critical collapse mechanism minimizes total plastic dissipation [^R0407]
- In a finite element setting, the exact collapse multiplier is assumed to be sufficiently approximated by a fine reference mesh solution treated as the 'truth' solution [^R0051]

### Example application
- Gurson's porous model was derived using limit analysis of a spherical void in a concentric unit cell of rigid-plastic von Mises material [^R0407]
- For that model, homogeneous strain rate boundary conditions were preferred over stress boundary conditions [^R0407]

# Practical guidance
- Use the upper bound (kinematic) and lower bound (static) estimates together, since the true collapse multiplier lies between them [^R0051]
- Check that the assumed rigid-plastic or elastic-perfectly plastic behaviour is a reasonable match for the real material, since hardening, softening or non-associated flow invalidate the bounds' accuracy [^R0051]
- For a homogeneous strain rate boundary condition choice, as used for porous materials, prefer it over stress boundary conditions [^R0407]

# Related concepts

- [upper bound theorem](/process_design_simulation/upper-bound-theorem.md)
- [lower bound theorem](/process_design_simulation/lower-bound-theorem.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [rigid-plastic material](/plasticity/rigid-plastic-material.md)
- [bound gap](/testing_characterisation/bound-gap.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [gurson tvergaard needleman model](/formability_failure/gurson-tvergaard-needleman-model.md)
- [homogenization](/process_design_simulation/homogenization.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 28, 29, 30, 78, 79
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 136, 147, 148, 150
