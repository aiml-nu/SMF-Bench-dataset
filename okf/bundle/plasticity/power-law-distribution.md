---
type: Model
title: power law distribution
description: Scale-free statistical distribution used to describe avalanche sizes; characterised by a scaling exponent.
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

Scale-free statistical distribution used to describe avalanche sizes; characterised by a scaling exponent.

# Key facts

- Mean-field models predict an avalanche size scaling exponent of tau = 1.5 for intermittent slip, reported as material-independent.[^R0011]
- A finite system truncates the power law by an exponential cutoff with a material constant S0.[^R0011]

# Equations

- $P(S) = S^{-\tau} e^{-S/S_0}$ — truncated power-law PDF of avalanche size S with exponent tau and cutoff size S0[^R0011]

# Related concepts

- [self-organized criticality](/plasticity/self-organized-criticality.md)
- [complementary cumulative distribution function](/testing_characterisation/complementary-cumulative-distribution-function.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 16
