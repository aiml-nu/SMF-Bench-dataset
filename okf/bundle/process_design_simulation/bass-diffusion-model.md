---
type: Model
title: bass diffusion model
description: A diffusion model describing the S-curve adoption of a new product through innovation and imitation coefficients and a potential market size.
tags: []
sources:
- id: R0545
  resource: /references/R0545.md
  title: 'Prospective Environmental Analyses of Emerging Technology: A Critique, a Proposed Methodology, and a Case Study on Incremental Sheet Forming'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A diffusion model describing the S-curve adoption of a new product through innovation and imitation coefficients and a potential market size.

# Key facts

- The Bass model has been found to fit sales data for most product introductions when its coefficients are tuned.[^R0545]
- In the ISF case study, innovation coefficient p was modeled as normal N(0.017, 0.0066) and imitation coefficient q as normal N(0.47, 0.09), taken from Van den Bulte's meta-analysis of industrial innovations.[^R0545]

# Equations

- $S(t) = \left(p + q \frac{F(t-1)}{m}\right)\left(m - F(t-1)\right)$ — Predicted sales in year t, where F is cumulative sales, p coefficient of innovation, q coefficient of imitation, m potential market size, t time in years.[^R0545]

# Related concepts

- [monte carlo simulation](/process_design_simulation/monte-carlo-simulation.md)

[^R0545]: Prospective Environmental Analyses of Emerging Technology: A Critique, a Proposed Methodology, and a Case Study on Incremental Sheet Forming (2020), p. 2, 10
