---
type: Model
title: material modelling
description: Description of the elastic-plastic behaviour of sheet metal, including the elastic-to-plastic transition, loading/unloading difference and batch-to-batch property scatter, needed for accurate springback prediction.
tags: []
sources:
- id: R0084
  resource: /references/R0084.md
  title: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Description of the elastic-plastic behaviour of sheet metal, including the elastic-to-plastic transition, loading/unloading difference and batch-to-batch property scatter, needed for accurate springback prediction.

# Key facts

- Careful description of the transition from elastic to plastic behaviour has a decisive effect on predicting the stress state before springback.[^R0084]
- Property fluctuations of a sheet material within and across batches are increasingly important to model and are currently handled via sampling and metamodeling.[^R0084]

# Related concepts

- [springback](/springback_residual/springback.md)
- [anisotropy](/plasticity/anisotropy.md)
- [flow curve](/hardening_microstructure/flow-curve.md)
- [elastic modulus](/plasticity/elastic-modulus.md)

[^R0084]: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem (2021), p. 5
