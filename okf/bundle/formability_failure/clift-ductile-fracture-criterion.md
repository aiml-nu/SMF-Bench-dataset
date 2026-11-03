---
type: Model
title: Clift ductile fracture criterion
description: A ductile fracture-based criterion used to estimate the uniaxial tensile limit strain at elevated temperature from a room temperature calibration.
tags: []
sources:
- id: R0320
  resource: /references/R0320.md
  title: Forming Limit Diagram (FLD) for sheet metal forming applications
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A ductile fracture-based criterion used to estimate the uniaxial tensile limit strain at elevated temperature from a room temperature calibration.

# Key facts

- The modified Clift criterion is used to determine the uniaxial tensile limit strain at elevated temperature; the constant C is calibrated from the room temperature flow stress curve at the reference strain rate.[^R0320]
- The limit strain is then combined with the flow stress curve at the actual temperature and strain rate to give FLC0 for the HBW or HSR criteria.[^R0320]

# Equations

- $\varepsilon_p = \frac{C}{d\bar{\sigma}}$ — Clift-type limit strain relation where C is a material-specific constant and the denominator is a stress-related term from the flow curve (exact form as garbled in source).[^R0320]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [strain rate sensitivity factor](/rate_temperature/strain-rate-sensitivity-factor.md)

[^R0320]: Forming Limit Diagram (FLD) for sheet metal forming applications (2021), p. 9
