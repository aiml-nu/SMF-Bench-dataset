---
type: Property
title: draft
description: Draft is the difference between original and final dimension (thickness in rolling, diameter in drawing) of a workpiece in a forming pass.
tags:
- draft
- rolling
- wire drawing
- reduction
- sheet metal
- forming
sources:
- id: R0325
  resource: /references/R0325.md
  title: Metal forming processes (lecture slides)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Draft is the reduction in thickness produced by rolling, defined as the difference between pre-rolling and post-rolling thickness. In rod and wire drawing the same quantity is the difference between original and final diameter. Draft is often expressed as a percentage reduction relative to the initial dimension.[^R0325][^R0403]

# Key facts
### Definition and measure
- Draft is the difference between initial and final thickness, with reduction r = d/t0.[^R0325]
- In wire and rod drawing, draft is the original diameter minus the final diameter of the drawn product.[^R0403]

### Example
- A 30 mm strip reduced to 22 mm in one pass has a draft of 8 mm and a 26.67% reduction.[^R0403]

### Influences
- Spreading in rolling grows with low width-to-thickness ratio and low friction.[^R0325]

# Equations
- Draft: $d = t_0 - t_f$, where $t_0$ is initial thickness and $t_f$ is final thickness.[^R0325][^R0403]
- Percent reduction: $\%\text{reduction} = \frac{d}{t_0}\times 100$, where $d$ is draft and $t_0$ is pre-rolling thickness.[^R0403]
- Wire drawing draft: $d = D_o - D_f$, where $D_o$ is original diameter and $D_f$ is final diameter.[^R0403]
- Maximum draft in flat rolling (limit form from text): $\Delta d_{max} = \mu^2 R$, where $\mu$ is the friction coefficient and $R$ is roll radius.[^R0325]

# Related concepts

- [rolling](/process_design_simulation/rolling.md)
- [friction](/tribology/friction.md)
- [maximum draft](/process_design_simulation/maximum-draft.md)
- [rod/wire drawing](/tooling_equipment/rod-wire-drawing.md)
- [reduction ratio](/process_design_simulation/reduction-ratio.md)

[^R0325]: Metal forming processes (lecture slides) (), p. 54, 56
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 93, 98, 155
