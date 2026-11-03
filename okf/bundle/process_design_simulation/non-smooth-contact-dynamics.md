---
type: Operation
title: non-smooth contact dynamics
description: Numerical approach for dynamic contact with adhesion and friction that handles velocity discontinuities without regularisation.
tags: []
sources:
- id: R0075
  resource: /references/R0075.md
  title: Interface models coupling adhesion and friction
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Numerical approach for dynamic contact with adhesion and friction that handles velocity discontinuities without regularisation.

# Key facts

- Non-smooth dynamics must be written with differential measures because velocities are discontinuous at contact.[^R0075]
- The Non-Smooth Contact Dynamics (NSCD) method was developed by Jean and Moreau and implemented in the LMGC code, where the RCCM model was also implemented.[^R0075]

# Related concepts

- [unilateral contact](/tribology/unilateral-contact.md)
- [friction](/tribology/friction.md)
- [cohesive zone model](/formability_failure/cohesive-zone-model.md)

[^R0075]: Interface models coupling adhesion and friction (2011), p. 8
