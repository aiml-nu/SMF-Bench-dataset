---
type: Model
title: truncated power law
description: Statistical model for avalanche size distributions combining a power law with an exponential cutoff, used to describe scale-free dislocation activity with a finite length scale.
tags: []
sources:
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Statistical model for avalanche size distributions combining a power law with an exponential cutoff, used to describe scale-free dislocation activity with a finite length scale.

# Key facts

- Dislocation avalanche size distributions in Au and an FCC high-entropy alloy are best described by a truncated power law rather than a pure power law, with exponent about 1.5 as predicted by mean-field theory.[^R0011]
- In Nb microcrystals the exponent is about 2.2, a clear deviation from mean-field theory, and the truncated power law is not significantly preferred.[^R0011]
- At 173 K in Nb the power-law scaling is lost and an exponential (Weibull) distribution with mean about 0.3 nm describes avalanche sizes.[^R0011]

# Equations

- $C(S) \propto S^{-\alpha} e^{-\lambda S}$ — Complementary cumulative distribution of event size S with power-law exponent alpha and exponential cutoff rate lambda.[^R0011]

# Related concepts

- [dislocation avalanche](/plasticity/dislocation-avalanche.md)
- [maximum likelihood estimation](/testing_characterisation/maximum-likelihood-estimation.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 64, 65, 83, 84
