---
type: Model
title: flow stress dislocation relation
description: Taylor-type relation linking flow stress to dislocation density and subgrain size.
tags: []
sources:
- id: R0111
  resource: /references/R0111.md
  title: Deformation Microstructure and Recovery
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Taylor-type relation linking flow stress to dislocation density and subgrain size.

# Key facts

- Flow stress is approximately related to total dislocation density including cell boundary dislocations, with alpha1 in the range 0.2 to 0.4.[^R0111]
- Flow stress can also be related to subgrain size D with exponent m between 0.5 and 1.[^R0111]
- Hardness is approximately three times the flow stress and is commonly used to follow recovery kinetics.[^R0111]

# Equations

- $\sigma=\sigma_0+\alpha_1 M G b\sqrt{\rho}$ — Flow stress; sigma0 frictional stress, M Taylor factor, G shear modulus, b Burgers vector, rho dislocation density, alpha1 constant about 0.2-0.4.[^R0111]
- $\sigma=\sigma_0+kD^{-m}$ — Flow stress versus subgrain size D; sigma0 frictional stress, k constant, m exponent between 0.5 and 1.[^R0111]
- $R=\frac{\sigma_d-\sigma}{\sigma_d-\sigma_r}$ — Extent of recovery R from deformed flow stress sigma_d, current flow stress sigma, and fully recrystallized flow stress sigma_r.[^R0111]

# Related concepts

- [recovery](/hardening_microstructure/recovery.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [hardness](/testing_characterisation/hardness.md)

[^R0111]: Deformation Microstructure and Recovery (2020), p. 13, 14
