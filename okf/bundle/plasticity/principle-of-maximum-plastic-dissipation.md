---
type: Model
title: principle of maximum plastic dissipation
description: Postulate that plastic dissipation at the actual stress is at least as large as for any other admissible stress, implying normality and convexity.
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

Postulate that plastic dissipation at the actual stress is at least as large as for any other admissible stress, implying normality and convexity.

# Key facts

- The plastic dissipation at the actual stress is at least as large as for any other admissible stress inside or on the yield surface, which implies the normality rule and convexity of the yield surface.[^R0051]
- Work-softening and perfectly plastic materials share this property, so the principle is a postulate in its own right.[^R0051]

# Equations

- $D_p(\dot\varepsilon^p)=\max_{\sigma^*:f(\sigma^*)\le 0}\sigma^*_{ij}\dot\varepsilon^p_{ij}$ — Plastic dissipation rate is the maximum of stress-power over all admissible stresses; sigma* admissible stress.[^R0051]

# Related concepts

- [associated flow rule](/plasticity/associated-flow-rule.md)
- [convexity of yield surface](/plasticity/convexity-of-yield-surface.md)
- [plastic dissipation](/plasticity/plastic-dissipation.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 40, 41
