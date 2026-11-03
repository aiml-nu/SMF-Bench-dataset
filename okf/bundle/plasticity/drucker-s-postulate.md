---
type: Model
title: drucker's postulate
description: Drucker's postulate is a stability postulate requiring non-negative net plastic work over a stress cycle, which implies convexity of the yield surface and the normality rule.
tags:
- drucker postulate
- stability postulate
- yield surface
- normality rule
- convexity
- plastic work
sources:
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Drucker's postulate is a stability postulate that defines work-hardening (stable) materials. It requires that the work done by an external agency during incremental loading is positive and that the net work over a loading-unloading cycle is nonnegative [^R0051]. It is stated as an equivalent to the principle of maximum plastic work for linear elasticity [^R0104]. Its consequences are convexity of the yield surface and the normality rule for plastic strain rate [^R0051].

# Key facts

### Work and cycle conditions
- Work done by an external agency during incremental loading is positive, and the net work over a loading-unloading cycle is nonnegative [^R0051].
- The net complementary work in an isothermal stress cycle is required to be negative when the cycle includes plastic deformation [^R0104].

### Perfectly plastic case
- For perfectly plastic materials, Drucker's inequalities reduce to sigma_ij d epsilon_ij > 0 and sigma_ij d epsilon^p_ij = 0 for the plastic part [^R0051].

### Consequences
- The postulate implies that the yield surface must be convex and that the plastic strain rate must follow the normality rule [^R0051].
- For linear elastic response without stiffness change, the principle of maximum plastic work implies that the yield surface in stress space is convex [^R0104].

# Equations
- Drucker's inequality: $(\sigma_{ij}-\sigma^*_{ij})\,\dot{\varepsilon}^p_{ij}\ge 0$, where $\sigma_{ij}$ is the current stress, $\sigma^*_{ij}$ is any admissible stress, and $\dot{\varepsilon}^p_{ij}$ is the plastic strain rate; the plastic strain rate cannot oppose the stress difference [^R0051].
- $(T-T_0):d\varepsilon^p \geq 0$, where $T$ is the current stress, $T_0$ is any admissible stress within the yield surface, and $d\varepsilon^p$ is the plastic strain increment [^R0104].

# Related concepts

- [associated flow rule](/plasticity/associated-flow-rule.md)
- [convexity of yield surface](/plasticity/convexity-of-yield-surface.md)
- [yield surface](/plasticity/yield-surface.md)
- [ilyushin's postulate](/plasticity/ilyushin-s-postulate.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 38, 39, 40
[^R0104]: Mechanics of Materials: Plasticity (2016), p. 4, 5
