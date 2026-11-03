---
type: Model
title: conventional crystal plasticity
description: Continuum crystal plasticity model that implicitly represents dislocations via slip rules and must be calibrated to a specific material; cannot capture large deformation gradients.
tags: []
sources:
- id: R0004
  resource: /references/R0004.md
  title: Modeling Near-Crack-Tip Plasticity From Nano- to Micro-Scales
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Continuum crystal plasticity model that implicitly represents dislocations via slip rules and must be calibrated to a specific material; cannot capture large deformation gradients.

# Key facts

- Conventional crystal plasticity implicitly represents dislocations through slip rules and must be calibrated per material using microstructure grain size, aspect ratio and orientation.[^R0004]
- Because geometrically necessary dislocations are excluded, conventional crystal plasticity underestimates work hardening in strain gradient dominated fields.[^R0004]

# Related concepts

- [geometrically necessary dislocation](/hardening_microstructure/geometrically-necessary-dislocation.md)
- [strain gradient plasticity](/plasticity/strain-gradient-plasticity.md)
- [slip localization](/formability_failure/slip-localization.md)

[^R0004]: Modeling Near-Crack-Tip Plasticity From Nano- to Micro-Scales (2010), p. 14, 15
