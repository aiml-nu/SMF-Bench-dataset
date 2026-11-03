---
type: Model
title: ludwik equation
description: Power-law hardening model relating true stress to plastic strain, used to represent general material hardening in the springback solution.
tags: []
sources:
- id: R0391
  resource: /references/R0391.md
  title: A Closed Form Solution for Predicting Springback in Bending of Beams Including Hardening Effect
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Power-law hardening model relating true stress to plastic strain, used to represent general material hardening in the springback solution.

# Key facts

- The stress-strain behaviour of a general material is represented by a form of the Ludwik equation with hardening strength K and hardening exponent n.[^R0391]
- The hardening exponent n is found as the slope of log stress against log strain, and K from the intercept; n lies between 0 and 1 for real materials.[^R0391]

# Equations

- $\sigma = K\varepsilon^{n} \text{ for } \varepsilon_t \le \varepsilon \le \varepsilon_{\max}, \quad \sigma = E\varepsilon \text{ for } \varepsilon \le \varepsilon_y$ — Elastic-plastic power-law model: sigma is stress, E Young's modulus, epsilon strain, K hardening strength, n hardening exponent, epsilon_y yield strain, epsilon_t strain at end of yield transition zone.[^R0391]

# Related concepts

- [hardening exponent](/hardening_microstructure/hardening-exponent.md)
- [hardening strength](/hardening_microstructure/hardening-strength.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0391]: A Closed Form Solution for Predicting Springback in Bending of Beams Including Hardening Effect (2009), p. 3, 4
