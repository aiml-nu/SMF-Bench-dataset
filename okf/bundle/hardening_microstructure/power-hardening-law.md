---
type: Model
title: power hardening law
description: Flow curve sigma = K epsilon^n used to relate effective stress and strain; K sets the stress level and n controls the strain to instability.
tags: []
sources:
- id: R0296
  resource: /references/R0296.md
  title: Investigation of a stress based failure criterion for sheet metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Flow curve sigma = K epsilon^n used to relate effective stress and strain; K sets the stress level and n controls the strain to instability.

# Key facts

- Increasing the hardening coefficient K shifts the stress based FLC upward without changing its shape, and does not change the strain based FLC.[^R0296]
- Increasing the strain hardening exponent n strongly changes the strain based FLC but has little effect on the stress based FLC.[^R0296]
- Al 2008-T4 was described with n = 0.285 and K = 539 MPa.[^R0296]

# Equations

- $\bar{\sigma} = K \bar{\varepsilon}^{n}$ — Effective stress equals K times effective strain raised to the strain hardening exponent n; K is the power hardening coefficient in MPa.[^R0296]

# Related concepts

- [stress based forming limit diagram](/formability_failure/stress-based-forming-limit-diagram.md)
- [strain based forming limit curve](/formability_failure/strain-based-forming-limit-curve.md)

[^R0296]: Investigation of a stress based failure criterion for sheet metal (2008), p. 7, 8, 12, 24, 25, 26
