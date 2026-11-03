---
type: Equation
title: subtangent
description: Function of the minor-to-major stress ratio used in the Danckert-Wanheim diffuse instability criterion.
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

Function of the minor-to-major stress ratio used in the Danckert-Wanheim diffuse instability criterion.

# Key facts

- The subtangent Z is computed from the stress ratio x and gives the equivalent strain at diffuse instability once prestrain is subtracted.[^R0120]

# Equations

- $Z=\frac{4(1-x+x^2)^{3/2}}{4-3x-3x^2+4x^3}$ — Subtangent Z as function of stress ratio x = sigma_min/sigma_max[^R0120]
- $s=\frac{d\varepsilon_{max}}{d\varepsilon_{min}}$ — Strain increment ratio s between major and minor principal strain increments[^R0120]
- $x=\frac{(1+R)s+R}{(1+R)+RRs}$ — Stress ratio x from strain ratio s and Lankford coefficient R (as written in the source)[^R0120]
- $\sigma_{eq}=\sqrt{\sigma_{max}^2+\sigma_{min}^2-\frac{2R}{1+R}\sigma_{max}\sigma_{min}}$ — Equivalent stress under Hill 1948 yield criterion with Lankford coefficient R[^R0120]

# Related concepts

- [diffuse necking](/formability_failure/diffuse-necking.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)

[^R0120]: A sheet metal necking formability diagram for nonlinear strain paths (2019), p. 5, 6
