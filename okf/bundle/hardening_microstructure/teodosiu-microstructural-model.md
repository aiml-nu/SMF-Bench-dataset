---
type: Model
title: teodosiu microstructural model
description: Dislocation-based microstructural strain-path model that describes the evolution of intragranular microstructure to predict the Bauschinger effect and work-hardening behaviour under strain-path changes.
tags: []
sources:
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Dislocation-based microstructural strain-path model that describes the evolution of intragranular microstructure to predict the Bauschinger effect and work-hardening behaviour under strain-path changes.

# Key facts

- In reverse shear, the microstructural model predicts stress responses for mild steel and dual phase steel that differ from the classical model, including after 10 and 30 percent pre-strain.[^R0288]
- In the sharp strip drawing test, the microstructural model gave lower total equilibrium iteration counts than the Abaqus Chaboche model for several blank holder force cases.[^R0288]

# Related concepts

- [chaboche model](/hardening_microstructure/chaboche-model.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [strain path dependence](/plasticity/strain-path-dependence.md)
- [springback](/springback_residual/springback.md)

[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 35, 44
