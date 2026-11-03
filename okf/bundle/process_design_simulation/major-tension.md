---
type: Property
title: major tension
description: Force per unit width in the sheet, T1 = sigma1*t and T2 = sigma2*t, used to analyse tension in stamping.
tags: []
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Force per unit width in the sheet, T1 = sigma1*t and T2 = sigma2*t, used to analyse tension in stamping.

# Key facts

- Tension (force per unit length) equals stress times current thickness, and T2 equals alpha times T1.[^R0412]
- Worked example: with K = 600 MPa, n = 0.22, strain 0.199 and 0.041 style values, t0 = 0.8 mm, the major tension was about 329 kN/m and minor tension about 107 kN/m.[^R0412]

# Equations

- $T_1=\sigma_1 t,\quad T_2=\alpha T_1$ — major tension and minor tension per unit width; t current thickness[^R0412]
- $T_1=\frac{K\bar\epsilon^{\,n}}{\sqrt{1-\alpha+\alpha^2}}\,t_0 e^{-(1+\beta)\epsilon_1}$ — major tension as function of major strain; K strength coefficient, n hardening exponent, t0 initial thickness[^R0412]

# Related concepts

- [stress ratio](/plasticity/stress-ratio.md)
- [yield locus](/plasticity/yield-locus.md)
- [thickness strain](/formability_failure/thickness-strain.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 97, 98, 99, 100
