---
type: Operation
title: cut-off stress strategy
description: Estimates friction coefficient from the normal stress at the peak nonlinearity and the cut-off stress where stick-slip stops.
tags: []
sources:
- id: R0025
  resource: /references/R0025.md
  title: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Estimates friction coefficient from the normal stress at the peak nonlinearity and the cut-off stress where stick-slip stops.

# Key facts

- The cut-off normal stress is taken as twice the peak normal stress, since the peak occurs at dimensionless stress about 0.5 and the cut-off at unity.[^R0025]
- Friction coefficient equals shear stress from ultrasound divided by cut-off stress, giving 0.5 times ultrasonic shear stress over peak normal stress.[^R0025]
- For pair S1-S4 the estimated friction coefficient was about 0.50 at 1.70 MPa shear and 0.59 at 2.30 MPa shear.[^R0025]

# Equations

- $\mu=\frac{\tau_{ultrasound}}{\sigma_{cut-off}}=0.5\frac{\tau_{ultrasound}}{\sigma_{peak}}$ — mu friction coefficient; tau ultrasound shear stress; sigma peak normal stress at maximum nonlinearity[^R0025]

# Related concepts

- [friction coefficient](/tribology/friction-coefficient.md)
- [contact nonlinearity](/tribology/contact-nonlinearity.md)
- [dimensionless stress](/tribology/dimensionless-stress.md)

[^R0025]: Measuring Friction at an Interface Using Nonlinear Ultrasonic Response (2018), p. 207, 208, 209, 210
