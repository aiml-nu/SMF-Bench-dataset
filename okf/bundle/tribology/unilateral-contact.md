---
type: Model
title: unilateral contact
description: Non-penetration condition between two bodies in which normal force is compressive only and normal gap is non-negative; in its strict form the Signorini conditions.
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

Non-penetration condition between two bodies in which normal force is compressive only and normal gap is non-negative; in its strict form the Signorini conditions.

# Key facts

- Strict Signorini conditions require that the normal contact force be compressive and the gap non-negative with their product equal to zero, which makes the normal law multivalued.[^R0075]
- Non-penetration can be enforced by penalization or compliance methods instead of strict Signorini conditions.[^R0075]

# Equations

- $R_n^- \ge 0,\quad u_n \ge 0,\quad R_n^- u_n = 0$ — Signorini conditions: compressive normal force R_n^- and normal gap u_n are non-negative and cannot both be nonzero.[^R0075]

# Related concepts

- [friction](/tribology/friction.md)
- [RCCM model](/formability_failure/rccm-model.md)

[^R0075]: Interface models coupling adhesion and friction (2011), p. 3, 6, 8
