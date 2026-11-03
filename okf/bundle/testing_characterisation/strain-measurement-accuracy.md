---
type: Property
title: strain measurement accuracy
description: Accuracy of strain measurement in the biaxial tester limits its use as FE input.
tags: []
sources:
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Accuracy of strain measurement in the biaxial tester limits its use as FE input.

# Key facts

- The strain accuracy of the Twente biaxial tester was about 5e-4 (from Chapter 3), sufficient for elastic region measurement but not accurate enough as input for FE simulation.[^R0302]
- Noise in measured strain inputs causes non-smooth, wavy stress strain curves in simulations.[^R0302]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [strain path dependency](/plasticity/strain-path-dependency.md)

[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 127, 129
