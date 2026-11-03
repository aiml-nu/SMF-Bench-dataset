---
type: Model
title: new formability diagram for nonlinear strain paths
description: Proposed approach that shifts the instability criterion by the first-stage equivalent strain so one family of curves, drawn from the origin, predicts remaining formability after any prior strain.
tags: []
sources:
- id: R0120
  resource: /references/R0120.md
  title: A sheet metal necking formability diagram for nonlinear strain paths
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Proposed approach that shifts the instability criterion by the first-stage equivalent strain so one family of curves, drawn from the origin, predicts remaining formability after any prior strain.

# Key facts

- The modified criterion subtracts the intermediate equivalent plastic strain from the instability strain: eps_eq,inst = Z - eps0 - eps1, so curves are drawn relative to the origin without parallel shifting.[^R0120]
- The remaining formability depends only on the equivalent strain of the first stage and the final loading condition, so the method applies to nonlinear paths in general.[^R0120]
- Predictions for first-stage equivalent strains of 0, 0.09 and 0.17 matched uniaxial-tension necking data; the 0.29 case exceeded the uniaxial necking strain and had no predicted curve.[^R0120]

# Equations

- $\bar{\varepsilon}_{eq,inst}=Z-\varepsilon_0-\bar{\varepsilon}_1$ — Remaining equivalent strain to diffuse necking after first-stage strain eps1; Z subtangent, eps0 prestrain[^R0120]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [diffuse necking](/formability_failure/diffuse-necking.md)
- [strain path](/formability_failure/strain-path.md)
- [subtangent](/formability_failure/subtangent.md)

[^R0120]: A sheet metal necking formability diagram for nonlinear strain paths (2019), p. 7, 13
