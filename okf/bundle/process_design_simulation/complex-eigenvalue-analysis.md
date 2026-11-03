---
type: Operation
title: complex eigenvalue analysis
description: Stability analysis that computes complex eigenvalues of a linearised system to identify self-excited friction vibrations.
tags: []
sources:
- id: R0023
  resource: /references/R0023.md
  title: 'Wear modeling and friction-induced noise: A review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Stability analysis that computes complex eigenvalues of a linearised system to identify self-excited friction vibrations.

# Key facts

- A complex eigenvalue has a real part giving damping and an imaginary part giving oscillation frequency; if the real part is negative the system is stable, otherwise self-excited growing vibrations occur.[^R0023]
- Complex eigenvalue analysis is computationally efficient and widely used in industry, but assumes linear behaviour and cannot detect self-excited vibrations in bi-stable systems.[^R0023]

# Equations

- $\lambda_i=\sigma_i\pm j\omega_{ij}$ — Eigenvalue of mode i, where sigma_i is the real part (negative means stable), j is the imaginary unit, and omega_ij is the natural frequency of the i-th mode.[^R0023]

# Related concepts

- [mass-spring-damper model](/process_design_simulation/mass-spring-damper-model.md)
- [transient dynamic analysis](/process_design_simulation/transient-dynamic-analysis.md)
- [mode-coupling](/springback_residual/mode-coupling.md)
- [friction-induced noise](/tribology/friction-induced-noise.md)

[^R0023]: Wear modeling and friction-induced noise: A review (2026), p. 25
