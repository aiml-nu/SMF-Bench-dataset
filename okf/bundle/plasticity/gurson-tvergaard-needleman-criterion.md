---
type: Model
title: gurson-tvergaard-needleman criterion
description: Pressure-dependent porous plasticity model with void volume fraction as main variable.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Pressure-dependent porous plasticity model with void volume fraction as main variable.

# Key facts

- The Gurson criterion is derived from an isolated void in a continuum and uses porosity as the main variable.[^R0077]
- Typical GTN correction parameters are q1 = 1.5, q2 = 1.03 and q3 = q1 squared.[^R0077]

# Equations

- $Q_p=\left(\frac{\sigma_e}{\sigma_0}\right)^2+2q_1\varphi_e\cosh\left(\frac{3q_2p_m}{2\sigma_0}\right)-1-q_3\varphi_e^2$ — GTN plastic potential; sigma_e effective stress, sigma_0 initial yield stress, p_m pressure, phi_e effective porosity.[^R0077]

# Related concepts

- [fleck-kuhn-mcmeeking criterion](/plasticity/fleck-kuhn-mcmeeking-criterion.md)
- [porosity](/quality_defects/porosity.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 287, 288
