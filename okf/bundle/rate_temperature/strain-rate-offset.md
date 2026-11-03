---
type: Operation
title: strain-rate offset
description: A small regularising offset added to the equivalent strain rate in rigid-plastic upper bound computations to avoid infinite plastic multipliers when the strain rate approaches zero.
tags: []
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

A small regularising offset added to the equivalent strain rate in rigid-plastic upper bound computations to avoid infinite plastic multipliers when the strain rate approaches zero.

# Key facts

- In rigid-plastic upper bound formulations the plastic multiplier becomes infinite as the equivalent strain rate approaches zero, which harms convergence; an offset parameter (strain-rate offset) is introduced to remove this singularity.[^R0051]
- The offset parameter should be of low order of magnitude compared with a typical equivalent strain rate; the smoothing decreases as the offset tends to zero, and a proper choice turns a divergent iteration into a convergent one.[^R0051]
- Smoothing the plastic potential with the offset shifts the potential curve slightly, by an amount close to the magnitude of the offset itself.[^R0051]

# Equations

- $\mu_m = \frac{\sigma_y}{3\,(\dot{\varepsilon}+\dot{\varepsilon}_{offset})}$ — Offset form of the plastic multiplier used in place of the singular original form; sigma_y is yield stress, epsilon-dot is equivalent strain rate, epsilon-dot offset is the strain-rate offset.[^R0051]

# Related concepts

- [upper bound theorem](/process_design_simulation/upper-bound-theorem.md)
- [newton-raphson method](/process_design_simulation/newton-raphson-method.md)
- [yield stress](/plasticity/yield-stress.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 119, 121, 122, 123, 124, 125
