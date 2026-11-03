---
type: Process
title: conventional spinning
description: Conventional spinning forms a rotating circular blank over a mandrel with a roller tool, keeping wall thickness nearly constant while deliberately reducing diameter.
tags:
- spinning
- metal forming
- incremental forming
- mandrel
- axisymmetric
- sheet metal
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0411
  resource: /references/R0411.md
  title: A review of the mechanics of metal spinning
- id: R0496
  resource: /references/R0496.md
  title: A review of process advancement of novel metal spinning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Conventional spinning is the forming of a rotating circular sheet blank over a mandrel using a roller tool, producing axisymmetric parts. The blank is formed to shape with nearly constant wall thickness and a deliberate diameter reduction, done in one or several passes. The final wall thickness therefore equals the blank thickness.

# Key facts

### Thickness and shape
- The final wall thickness equals the blank thickness, and the diameter is deliberately reduced over the whole length or in specific areas [^R0411]
- The wall thickness remains nearly constant, so the final wall thickness equals the blank thickness (also described as compression forming) [^R0496]

### Process
- The sheet is clamped between a mandrel and a clamp on a rotating spindle, and a roller tool progressively forces the sheet onto the mandrel [^R0151]
- Conventional spinning must usually be performed in several passes to form the blank without wrinkling [^R0411]
- Conventional spinning is typically performed at room temperature [^R0496]

### Limits
- Multi-pass conventional spinning of commercially pure aluminium has a maximum spinning ratio of 2.5, whereas a single pass with a multi-roller head reached spinning ratios up to 3.3 [^R0411]

### Analysis
- Finite element analysis of spinning shows strain concentrations in localized regions of the formed part that can be identified on the mesh [^R0151]

# Practical guidance
- Use several passes to form the blank without wrinkling, since single-pass forming is usually not sufficient [^R0411]
- For commercially pure aluminium, keep the multi-pass spinning ratio at or below 2.5; a multi-roller head in a single pass reached up to 3.3 in the reported work [^R0411]

# Related concepts

- [metal spinning](/process_design_simulation/metal-spinning.md)
- [flexible spinning](/tooling_equipment/flexible-spinning.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [spinning ratio](/formability_failure/spinning-ratio.md)
- [power spinning](/plasticity/power-spinning.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 76
[^R0411]: A review of the mechanics of metal spinning (2010), p. 2, 4, 5, 6
[^R0496]: A review of process advancement of novel metal spinning (2014), p. 5, 7
