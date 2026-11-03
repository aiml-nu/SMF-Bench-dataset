---
type: Process
title: constant radius forming
description: Bend segments are formed to the final radius in successive passes, with segment length set by the bend angle increment per pass.
tags: []
sources:
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Bend segments are formed to the final radius in successive passes, with segment length set by the bend angle increment per pass.

# Key facts

- Constant radius bending can be used only when both male and female rolls contact the bend line; it is used in cases such as products with very large radius-to-thickness ratio where constant arc would overbend the last pass beyond what the mill can accommodate.[^R0490]
- For a 90 degree final angle with 22.5 degree increment per pass, the element bent in that pass is 0.25 times the total length, or 0.125 times L if split into two equal halves.[^R0490]

# Equations

- $L_1 = \frac{\beta}{\alpha}L$ — segment length formed in a pass; beta bend angle increment per pass, alpha total bend angle, L total element length[^R0490]

# Related concepts

- [constant arc length forming](/process_design_simulation/constant-arc-length-forming.md)
- [bend line](/tooling_equipment/bend-line.md)

[^R0490]: Roll Forming Handbook (2005), p. 107, 108
