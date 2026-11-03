---
type: Model
title: NADDRG empirical model
description: Empirical FLC equation from the North American Deep Drawing Research Group giving FLC0 from thickness and strain hardening exponent.
tags: []
sources:
- id: R0059
  resource: /references/R0059.md
  title: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Empirical FLC equation from the North American Deep Drawing Research Group giving FLC0 from thickness and strain hardening exponent.

# Key facts

- The NADDRG model gives FLC as two lines through the plane-strain point, with slopes of about 45 degrees on the left and 20 degrees on the right.[^R0059]
- The NADDRG equation is valid for sheet thinner than 3.175 mm.[^R0059]
- For DC01 the NADDRG model estimated FLC0 with a 2.3% error and gave an average FLC error of 15.63%.[^R0059]

# Equations

- $\varepsilon_0 = (23.3 + 14.13\, t_0)\, n^{0.21}$ — NADDRG forming limit strain at plane strain in engineering strain percent; t0 sheet thickness in mm and n strain hardening exponent.[^R0059]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [sheet thickness](/quality_defects/sheet-thickness.md)

[^R0059]: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models (2024), p. 16, 21, 22
