---
type: Model
title: potential hardening model
description: Material constitutive model in which true stress equals strength coefficient times plastic strain raised to the hardening exponent, used here for elastic recovery prediction of steel sheets.
tags: []
sources:
- id: R0392
  resource: /references/R0392.md
  title: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Material constitutive model in which true stress equals strength coefficient times plastic strain raised to the hardening exponent, used here for elastic recovery prediction of steel sheets.

# Key facts

- The potential hardening law sigma = K * epsilon^n is used above yield; K is the strength coefficient and n is the hardening exponent, both obtainable from a tensile test together with the elastic modulus and yield stress.[^R0392]
- The model is described as offering accuracy comparable to other elastoplastic models for steel while requiring only basic tensile data.[^R0392]
- Hardening exponent n is primarily linked to the crystal structure (unit cell type) of the metal; for stainless steel a characteristic value of about 0.52 and for tempered medium carbon steel about 0.10 are given in the cited literature.[^R0392]

# Equations

- $\sigma = K \epsilon^{n} \quad \text{if } \sigma \ge \sigma_y$ — Power-law hardening in the plastic zone; sigma is true stress, epsilon strain, K strength coefficient, n hardening exponent, sigma_y yield stress.[^R0392]
- $\sigma = E\epsilon \quad \text{if } \sigma < \sigma_y$ — Linear elastic zone; E is modulus of elasticity.[^R0392]

# Related concepts

- [springback](/springback_residual/springback.md)
- [hardening exponent](/hardening_microstructure/hardening-exponent.md)
- [strength coefficient](/hardening_microstructure/strength-coefficient.md)
- [elastic recovery](/springback_residual/elastic-recovery.md)

[^R0392]: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet (2023), p. 2, 3, 4, 5
