---
type: Test Method
title: hole drilling method
description: Destructive mechanical residual stress measurement that drills a small hole and converts the relieved surface strains into principal stresses.
tags:
- residual stress
- hole drilling
- destructive testing
- strain gauge
- rosette
- sheet metal
sources:
- id: R0306
  resource: /references/R0306.md
  title: Introduction to Residual Stress
- id: R0309
  resource: /references/R0309.md
  title: Analysis of residual stresses
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The hole drilling method is a destructive mechanical technique for measuring residual stress. A small hole is drilled into the stressed part, and the strains released around it are monitored, typically by a centred rosette strain gauge. The relieved strains are converted into principal stress magnitude and direction. It is classed among mechanical methods that measure macro residual stresses from released strains [^R0306].

# Key facts

### Method and applicability
- Stress relaxation from drilling a hole at the centre of a rosette strain gauge is monitored by the gauges to calculate principal stress magnitude and direction [^R0309].
- Hole drilling and ring coring are considered almost non-destructive when the holes or slots are very small [^R0306].
- Mechanical methods such as boring-out, cutting-off, hole drilling and ring coring are destructive and measure macro residual stresses from released strains [^R0306].

### Stress limits
- ASTM E837 specifies that hole-drilling stresses should be below 50% of yield [^R0311].
- Corrections can extend the method to about 90% of yield, which is rarely done in practice [^R0311].
- The ring-core method, which uses an annular groove around a rosette to create an unconstrained island, allows use even when bulk stresses approach yield [^R0311].

### Geometry limits
- A diameter-to-depth ratio of about 1 is a practical limit because sensitivity falls rapidly with depth [^R0311].
- The integral method is best for non-uniform stress fields that vary rapidly with depth [^R0311].

# Equations
- Principal stresses from hole-drilling strains: $\sigma_{max},\sigma_{min} = -\frac{E}{2}\left[\frac{\varepsilon_3+\varepsilon_1}{(1+\nu)\bar{a}} \mp \frac{\sqrt{(\varepsilon_3-\varepsilon_1)^2+(\varepsilon_3+\varepsilon_1-2\varepsilon_2)^2}}{\bar{b}}\right]$ [^R0311]
- Where $E$ is Young's modulus, $\nu$ is Poisson's ratio, $\varepsilon_1$, $\varepsilon_2$, $\varepsilon_3$ are rosette strain readings, and $\bar{a}$, $\bar{b}$ are calibration constants depending on hole diameter and depth [^R0311].

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [ring coring method](/testing_characterisation/ring-coring-method.md)
- [curvature method](/testing_characterisation/curvature-method.md)
- [yield stress](/plasticity/yield-stress.md)

[^R0306]: Introduction to Residual Stress (1987), p. 6, 7
[^R0309]: Analysis of residual stresses (2012), p. 5
[^R0311]: Residual stress and its role in failure (2007), p. 8, 10
