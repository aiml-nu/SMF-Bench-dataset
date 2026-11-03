---
type: Operation
title: multi pass asymmetric single point incremental forming
description: Two-pass or multi-stage forming uses a preform with steep walls and offsets so material bends into the part, equalising strain and avoiding thinning-induced failure.
tags: []
sources:
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Two-pass or multi-stage forming uses a preform with steep walls and offsets so material bends into the part, equalising strain and avoiding thinning-induced failure.

# Key facts

- Two-pass forming equalises strain by creating high strain in the preform where the final part has low strain, and vice versa, and alleviates the thinning band at high draw angles.[^R0492]
- In a 70 degree cone example, a preform bending the flange to 55 degrees with undeformed thickness gives a final thickness of 0.72 mm, versus 0.41 mm from the single-pass sine law.[^R0492]
- Steep flanges (final wall angle 80-90 degrees) need multi-stage forming with increasing wall angle in stages; too large an angle increase between stages can cause wrinkling or folding.[^R0492]

# Equations

- $\frac{t_f}{t_p} = \frac{\sin\phi_f}{\sin\phi_p}$ — Two-pass sine law: t_f final wall thickness, t_p preform wall thickness, phi_f final wall angle, phi_p preform wall angle[^R0492]

# Related concepts

- [wall thinning](/quality_defects/wall-thinning.md)
- [sine law](/plasticity/sine-law.md)
- [wrinkling](/quality_defects/wrinkling.md)

[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 14, 19
