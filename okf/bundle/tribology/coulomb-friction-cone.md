---
type: Model
title: coulomb friction cone
description: Coulomb threshold on the tangential force relative to normal force that must be exceeded before reverse tangential sliding can start in an adhesive interface.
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

Coulomb threshold on the tangential force relative to normal force that must be exceeded before reverse tangential sliding can start in an adhesive interface.

# Key facts

- When a reverse tangential force is applied, the Coulomb threshold mu times the normal force must be reached before reverse tangential sliding occurs.[^R0075]
- In the presence of adhesion, the tangential force must cross the Coulomb cone before reverse sliding occurs.[^R0075]
- The friction coefficient in the RCCM model is a function of the intensity of adhesion, so friction grows as adhesion decreases.[^R0075]

# Equations

- $|R_t - \beta^2 C_t u_t| \le \mu (1-\beta) R_n^-$ — Friction (Coulomb) condition in the RCCM law: beta is intensity of adhesion, C_t tangential stiffness, u_t tangential relative displacement, R_t tangential contact force, R_n^- compressive normal force magnitude, mu friction coefficient.[^R0075]

# Related concepts

- [friction](/tribology/friction.md)
- [adhesion](/tribology/adhesion.md)
- [intensity of adhesion](/plasticity/intensity-of-adhesion.md)

[^R0075]: Interface models coupling adhesion and friction (2011), p. 3, 4, 7
