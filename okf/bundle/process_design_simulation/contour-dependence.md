---
type: Phenomenon
title: contour dependence
description: Variation of J values among element rings (domain dependence); in incremental plasticity it reflects physical path dependence rather than mesh error.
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

Variation of J values among element rings (domain dependence); in incremental plasticity it reflects physical path dependence rather than mesh error.

# Key facts

- Strong differences between contours in gross plasticity arise from deformation versus incremental plasticity differences, not from mesh approximation, so mesh refinement does not remove them.[^R0280]
- The first ring of elements abutting the crack front gives an inaccurate J estimate, so at least several contours should be checked.[^R0280]
- A contour that touches the specimen boundary has no complete outer element ring and gives wrong J values.[^R0280]

# Related concepts

- [path-dependence of the J-integral](/formability_failure/path-dependence-of-the-j-integral.md)
- [domain integral method](/process_design_simulation/domain-integral-method.md)
- [far-field J](/formability_failure/far-field-j.md)

[^R0280]: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity (2001), p. 14, 22, 27
