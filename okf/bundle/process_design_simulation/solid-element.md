---
type: Equipment
title: solid element
description: Three-dimensional sheet FE element that allows two-sided contact and through-thickness compression but is costly for whole-part analysis.
tags: []
sources:
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Three-dimensional sheet FE element that allows two-sided contact and through-thickness compression but is costly for whole-part analysis.

# Key facts

- Solid elements require several rows through the thickness and aspect ratios near 1, which limits their use for whole-part sheet analysis at current computer speeds.[^R0578]
- Three-dimensional solid elements can produce spurious hourglass-type deformation modes that need special treatment.[^R0578]

# Related concepts

- [shell element](/process_design_simulation/shell-element.md)
- [membrane element](/process_design_simulation/membrane-element.md)

[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 5
