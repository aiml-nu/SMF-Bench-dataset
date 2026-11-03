---
type: Property
title: far-field J
description: The saturated J value reached for a contour far from the crack tip; the reliable J to report, obtained when J no longer changes with domain size.
tags: []
sources:
- id: R0280
  resource: /references/R0280.md
  title: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

The saturated J value reached for a contour far from the crack tip; the reliable J to report, obtained when J no longer changes with domain size.

# Key facts

- The highest J value calculated for any contour at a given load is the best approximation to the saturated far-field J; values should not be averaged.[^R0280]
- The contour must surround the plastic zone and pass only through elastic material for path independence to hold in contained yielding.[^R0280]
- In the C(T) example the far-field value was reached at contour 16 in large-strain analysis and at contour 2 in small-strain analysis.[^R0280]

# Related concepts

- [J-integral](/formability_failure/j-integral.md)
- [path-dependence of the J-integral](/formability_failure/path-dependence-of-the-j-integral.md)
- [contour dependence](/process_design_simulation/contour-dependence.md)

[^R0280]: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity (2001), p. 11, 26, 27, 30
