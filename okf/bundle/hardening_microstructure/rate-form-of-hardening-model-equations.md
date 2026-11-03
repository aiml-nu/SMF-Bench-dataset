---
type: Equation
title: rate form of hardening model equations
description: Hardening equations are integrated numerically by differentiating the self-compensation term with respect to equivalent plastic strain rate, rather than integrating it analytically.
tags: []
sources:
- id: R0277
  resource: /references/R0277.md
  title: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Hardening equations are integrated numerically by differentiating the self-compensation term with respect to equivalent plastic strain rate, rather than integrating it analytically.

# Key facts

- Deriving the rate of the self-compensation term is a trivial extension for any arbitrary hardening model, while its analytical integration may be difficult or impossible.[^R0277]
- The contributions of the scalar functions g and h in the Teodosiu-Hu (TH) model can be deduced directly from its base equations.[^R0277]

# Equations

- $\dot{X}^{*} = \frac{\partial X^{*}}{\partial \bar{p}}\,\dot{\bar{p}}$ — Rate of the self-compensation term equal to its derivative with respect to equivalent plastic strain times the equivalent plastic strain rate[^R0277]

# Related concepts

- [self-compensation of isotropic hardening](/hardening_microstructure/self-compensation-of-isotropic-hardening.md)
- [armstrong-frederick kinematic hardening](/hardening_microstructure/armstrong-frederick-kinematic-hardening.md)
- [equivalent plastic strain](/plasticity/equivalent-plastic-strain.md)

[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 5
