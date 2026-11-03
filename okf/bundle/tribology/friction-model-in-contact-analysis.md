---
type: Model
title: friction model in contact analysis
description: Friction options available for contact pairs in structural contact analysis, including static Coulomb and exponential dynamic Coulomb models with cohesion and a tangential traction limit.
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

Friction options available for contact pairs in structural contact analysis, including static Coulomb and exponential dynamic Coulomb models with cohesion and a tangential traction limit.

# Key facts

- Static Coulomb friction uses a static frictional coefficient; exponential dynamic Coulomb friction can only be used in time-dependent analysis because the coefficient depends on slip velocity.[^R0077]
- A cohesion sliding resistance traction must be overcome before sliding starts, and a maximum tangential traction can cap the friction force independent of normal pressure (default unlimited).[^R0077]
- The exponential dynamic model additionally requires a dynamic frictional coefficient and a friction decay coefficient.[^R0077]
- Friction becomes active when the contact gap falls below a detection tolerance, whose default is 10 to the power -6 times the overall model size.[^R0077]

# Related concepts

- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [contact analysis](/process_design_simulation/contact-analysis.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 572, 574
