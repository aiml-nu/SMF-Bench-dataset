---
type: Model
title: generalized standard material
description: Thermodynamic framework where evolution equations are generalized gradients of a convex non-negative plastic potential, which automatically satisfies the second law.
tags: []
sources:
- id: R0108
  resource: /references/R0108.md
  title: 'On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Thermodynamic framework where evolution equations are generalized gradients of a convex non-negative plastic potential, which automatically satisfies the second law.

# Key facts

- If the plastic potential is convex with g >= 0 and g(0)=0, the dissipation satisfies D >= lambda g, so the second law of thermodynamics is automatically fulfilled.[^R0108]
- The Helmholtz energy is decomposed into an elastic part and a plastic hardening part, and the stress follows from the Coleman-Noll procedure.[^R0108]

# Equations

- $L^p = \lambda \partial_\Sigma g, \quad \dot{\alpha} = \lambda \partial_Q g$ — Associated flow rule and hardening rule; lambda >= 0 plastic multiplier, g plastic potential, Sigma Mandel stress, Q thermodynamic force, alpha internal variables.[^R0108]

# Related concepts

- [plastic potential](/plasticity/plastic-potential.md)
- [yield surface](/plasticity/yield-surface.md)

[^R0108]: On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework (2014), p. 5
