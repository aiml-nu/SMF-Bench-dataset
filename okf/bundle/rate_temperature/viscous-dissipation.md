---
type: Phenomenon
title: viscous dissipation
description: Rate-dependent energy loss added to interface damage laws to make the response depend on loading velocity and to regularise numerical solutions.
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

Rate-dependent energy loss added to interface damage laws to make the response depend on loading velocity and to regularise numerical solutions.

# Key facts

- Viscous dissipation is included in only a few interface models, such as the RCCM model and the Chaboche model, where it can serve numerical regularization.[^R0075]
- In the RCCM model the viscous dissipation power is proportional to the square of the rate of change of the intensity of adhesion.[^R0075]

# Equations

- $D^v = b\,\dot{\beta}^2$ — Viscous dissipation power in the RCCM model: b viscosity parameter, beta-dot rate of change of intensity of adhesion.[^R0075]

# Related concepts

- [RCCM model](/formability_failure/rccm-model.md)

[^R0075]: Interface models coupling adhesion and friction (2011), p. 3, 8
