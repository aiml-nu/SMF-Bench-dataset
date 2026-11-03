---
type: Model
title: conventional plasticity model
description: Standard rate-dependent power-law plasticity with back stress and Voce hardening used as the baseline in comparisons; it gives yield-like behaviour without large-scale inhomogeneity.
tags: []
sources:
- id: R0008
  resource: /references/R0008.md
  title: Microstructure in plasticity without nonconvexity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Standard rate-dependent power-law plasticity with back stress and Voce hardening used as the baseline in comparisons; it gives yield-like behaviour without large-scale inhomogeneity.

# Key facts

- In the conventional model the yield-like response starts at an applied nondimensional stress of about 0.95 and no large-scale inhomogeneity or stick-slip develops.[^R0008]

# Equations

- $\dot{\gamma}^p=\dot{\gamma}_0\,\mathrm{sgn}(T-\beta)\left|\frac{T-\beta}{g}\right|^{1/m}$ — Power-law plastic strain rate with rate sensitivity m, back stress beta, strength g and reference strain rate gamma0_dot (reconstructed)[^R0008]

# Related concepts

- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [yield stress](/plasticity/yield-stress.md)
- [saturation stress](/hardening_microstructure/saturation-stress.md)

[^R0008]: Microstructure in plasticity without nonconvexity (2016), p. 5, 32, 33
