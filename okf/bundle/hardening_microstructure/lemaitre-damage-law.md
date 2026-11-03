---
type: Model
title: lemaitre damage law
description: Ductile damage evolution law linking damage rate to equivalent plastic strain rate and strain energy release rate, with an elastic energy threshold.
tags: []
sources:
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Ductile damage evolution law linking damage rate to equivalent plastic strain rate and strain energy release rate, with an elastic energy threshold.

# Key facts

- An improved Lemaitre law introduces an initial elastic energy threshold Y_ei below which no damage occurs, and a material parameter beta_d controlling damage evolution.[^R0337]

# Equations

- $\dot d=\frac{1}{1-d}\left(\frac{Y_e-Y_{ei}}{S_d}\right)^{s_d}\beta_d\dot\lambda \text{ if } Y_e\geq Y_{ei}, \text{ else } 0$ — Damage rate; Y_e strain energy release rate, Y_ei threshold, S_d, s_d, beta_d material parameters, lambda-dot plastic multiplier rate.[^R0337]

# Related concepts

- [continuum damage mechanics](/formability_failure/continuum-damage-mechanics.md)
- [strain localization](/formability_failure/strain-localization.md)

[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 6
