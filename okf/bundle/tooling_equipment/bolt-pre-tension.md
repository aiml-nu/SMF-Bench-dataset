---
type: Operation
title: bolt pre-tension
description: Modelling of a pre-stress force in tightened bolts applied in a solid mechanics model, defined either as a force or as a stress over the bolt cross section.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Modelling of a pre-stress force in tightened bolts applied in a solid mechanics model, defined either as a force or as a stress over the bolt cross section.

# Key facts

- Pre-tension can be specified as a total force for the bolt or as a stress, in which case the force equals the stress multiplied by the actual cross-section area of the selected bolt.[^R0077]
- If a bolt is cut by a symmetry plane, the modelled force is half the real force; automatic symmetry detection compensates for this and reports results for the whole bolt.[^R0077]
- Each bolt is selected by a cross section that must be an internal boundary where bolt stress is measured.[^R0077]

# Related concepts

- [symmetry condition](/process_design_simulation/symmetry-boundary-condition.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 577, 578, 579
