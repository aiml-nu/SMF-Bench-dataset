---
type: Operation
title: reliability-based design optimization
description: Optimisation with probabilistic constraints on failure modes, solved with response surface models and Monte Carlo sampling.
tags: []
sources:
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Optimisation with probabilistic constraints on failure modes, solved with response surface models and Monte Carlo sampling.

# Key facts

- Probabilistic constraints are defined as allowable failure probabilities; reliability index beta relates to failure probability by Pf = 1 - Phi(beta).[^R0406]
- Response surface methodology with Latin hypercube sampling (50 finite element runs) was used to build second-order models for the limit states, and failure probability was estimated with one million samples.[^R0406]
- Reliability-based optimisation needs more iterations than deterministic optimisation to converge, and the objective decrease was smaller for higher reliability levels.[^R0406]

# Equations

- $P_f = 1 - \Phi(\beta)$ — Failure probability from reliability index beta; Phi is the standard normal cumulative distribution function.[^R0406]
- $P_f = N_{fail}/N_{total}$ — Monte Carlo estimate of failure probability: failing samples over total samples.[^R0406]

# Related concepts

- [response surface methodology](/process_design_simulation/response-surface-methodology.md)
- [monte carlo simulation](/process_design_simulation/monte-carlo-simulation.md)
- [loading path](/process_design_simulation/loading-path.md)

[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 29, 30, 34, 36
