---
type: Model
title: modified ludwik stress-strain relation
description: Elastic-plastic constitutive law with a linear elastic branch below yield and a power-law (Ludwik-type) hardening branch above yield, used to predict springback.
tags: []
sources:
- id: R0399
  resource: /references/R0399.md
  title: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Elastic-plastic constitutive law with a linear elastic branch below yield and a power-law (Ludwik-type) hardening branch above yield, used to predict springback.

# Key facts

- The material is elastic (sigma = E epsilon) up to the yield stress sigma_o, and beyond yield the stress follows a power law in plastic strain.[^R0399]
- The relation is applied to a wide sheet, so the stress-strain law is assumed identical in tension and compression.[^R0399]
- Continuity of stress at yield defines the constant K = sigma_o (E/sigma_o)^n and yield strain epsilon_o = (K/E)^(1/(1-n)).[^R0399]

# Equations

- $\sigma=E\varepsilon\ (\varepsilon\le\sigma_o/E),\qquad \sigma=\sigma_o\left(\frac{E\varepsilon}{\sigma_o}\right)^{n}\ (\varepsilon\ge\sigma_o/E)$ — Modified Ludwik law: sigma true stress, epsilon true strain, E Young's modulus, sigma_o yield stress, n strain hardening index.[^R0399]
- $\sigma=K\varepsilon^{n},\quad K=\sigma_o\left(\frac{E}{\sigma_o}\right)^{n}$ — Plastic branch written as a power law with strength coefficient K.[^R0399]

# Related concepts

- [yield stress](/plasticity/yield-stress.md)
- [strain hardening index](/hardening_microstructure/strain-hardening-index.md)
- [young's modulus](/plasticity/young-s-modulus.md)
- [springback](/springback_residual/springback.md)

[^R0399]: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation (2013), p. 2, 3
