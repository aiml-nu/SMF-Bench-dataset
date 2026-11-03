---
type: Phenomenon
title: rigid body translation
description: Accumulated translation of the sheet between successive stages in multi-pass SPIF, producing stepped features if not compensated.
tags: []
sources:
- id: R0447
  resource: /references/R0447.md
  title: 'Single point incremental forming: state-of-the-art and prospects'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Accumulated translation of the sheet between successive stages in multi-pass SPIF, producing stepped features if not compensated.

# Key facts

- Rigid-body translation accumulates between subsequent stages and, if not accounted for in the toolpath, leaves undesirable stepped features in the final part.[^R0447]
- Both outside-in and inside-out multi-pass paths produce some rigid-body translation, and its magnitude decreases as yield stress or sheet thickness increases.[^R0447]

# Related concepts

- [multi-stage forming](/process_design_simulation/multi-stage-forming.md)
- [springback](/springback_residual/springback.md)
- [toolpath generation](/process_design_simulation/toolpath-generation.md)

[^R0447]: Single point incremental forming: state-of-the-art and prospects (2018), p. 11, 12
