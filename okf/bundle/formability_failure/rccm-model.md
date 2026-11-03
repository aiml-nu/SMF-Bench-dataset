---
type: Model
title: RCCM model
description: Raous-Cangemi-Cocou-Monerie interface law coupling adhesion, friction, unilateral contact and viscosity; shown to be a special case of the unified Del Piero-Raous framework.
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

Raous-Cangemi-Cocou-Monerie interface law coupling adhesion, friction, unilateral contact and viscosity; shown to be a special case of the unified Del Piero-Raous framework.

# Key facts

- The RCCM model is a special case of the general unified interface framework and uses a viscosity parameter, friction coefficient, initial normal and tangential stiffness, and adhesion energy as constitutive parameters.[^R0075]
- Viscosity in the RCCM model reduces instability and the occurrence of jumps in the solution because it lowers the slope of the weakening branch.[^R0075]
- Under constant load in a viscous RCCM cycle, the intensity of adhesion keeps decreasing (creep) although the contact force stays constant.[^R0075]

# Equations

- $\dot{\beta} = -\frac{1}{b}\left(\omega - \beta\left(C_n u_n^2 + C_t |u_t|^2\right)\right)$ — Evolution of the intensity of adhesion beta in the RCCM model: b viscosity parameter, omega adhesion energy, C_n and C_t normal and tangential stiffness, u_n and u_t normal and tangential relative displacements.[^R0075]

# Related concepts

- [cohesive zone model](/formability_failure/cohesive-zone-model.md)
- [adhesion](/tribology/adhesion.md)
- [friction](/tribology/friction.md)
- [viscous dissipation](/rate_temperature/viscous-dissipation.md)
- [unilateral contact](/tribology/unilateral-contact.md)

[^R0075]: Interface models coupling adhesion and friction (2011), p. 5, 7, 8
