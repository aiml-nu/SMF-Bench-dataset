---
type: Equipment
title: VUMAT user subroutine
description: Fortran user material subroutine that adds custom constitutive models to ABAQUS/Explicit.
tags: []
sources:
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Fortran user material subroutine that adds custom constitutive models to ABAQUS/Explicit.

# Key facts

- CPB06ex2, BBC2008-8p and BBC2008-16p were implemented in ABAQUS/Explicit through VUMAT subroutines, while Hill'48 and von Mises were available in the ABAQUS library.[^R0389]

# Related concepts

- [radial return algorithm](/process_design_simulation/radial-return-algorithm.md)
- [CPB06ex2 yield criterion](/plasticity/cpb06ex2-yield-criterion.md)

[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 53, 101
