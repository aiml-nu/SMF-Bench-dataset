---
type: Model
title: extrusion pressure
description: Ram pressure needed for extrusion, from ideal plus friction terms (Johnson-type formula) with empirical correction.
tags: []
sources:
- id: R0325
  resource: /references/R0325.md
  title: Metal forming processes (lecture slides)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Ram pressure needed for extrusion, from ideal plus friction terms (Johnson-type formula) with empirical correction.

# Key facts

- Ideal ram pressure equals average flow stress times ln(re); friction adds to this, making actual pressure higher.[^R0325]
- Johnson's empirical formula uses constants a = 0.8 and b between 1.2 and 1.5 for a given die angle.[^R0325]
- Higher die angles cause steeper initial pressure buildup.[^R0325]

# Equations

- $Y_f = \frac{K}{n+1}\varepsilon^n$ — Average flow stress from integrating the flow curve K epsilon^n up to maximum strain; K strength coefficient, n strain hardening exponent[^R0325]
- $p = Y_f \ln(r_e)$ — Ideal extrusion ram pressure[^R0325]
- $p = a Y_f(\ln r_e) ... + b\,p_f$ — Johnson-type extrusion pressure with empirical constants a and b and friction term; a=0.8, b=1.2-1.5[^R0325]

# Related concepts

- [extrusion ratio](/plasticity/extrusion-ratio.md)
- [friction](/tribology/friction.md)
- [die angle](/tooling_equipment/die-angle.md)
- [flow stress](/plasticity/flow-stress.md)

[^R0325]: Metal forming processes (lecture slides) (), p. 29, 30, 31
