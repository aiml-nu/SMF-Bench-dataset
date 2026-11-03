---
type: Model
title: asymmetric damage model
description: Phase field formulation where only tensile or positive strain energy degrades, so compression does not cause damage; used for polymers.
tags: []
sources:
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Phase field formulation where only tensile or positive strain energy degrades, so compression does not cause damage; used for polymers.

# Key facts

- Damage onset in many polymers occurs at lower deviatoric stress under dilatational loading than under compression, which symmetric models do not capture.[^R0113]
- The Miehe spectral model gives a higher deviatoric stress at yield under compressive volumetric stress, agreeing better with molecular dynamics results.[^R0113]

# Related concepts

- [phase field damage model](/formability_failure/phase-field-damage-model.md)
- [yield criterion](/plasticity/yield-criterion.md)

[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 62, 73
