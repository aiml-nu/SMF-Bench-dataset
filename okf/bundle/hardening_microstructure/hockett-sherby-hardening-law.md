---
type: Model
title: Hockett-Sherby hardening law
description: Saturation-type hardening equation used to describe flow stress of 2024-O aluminium alloy in the simulation.
tags: []
sources:
- id: R0354
  resource: /references/R0354.md
  title: Research on Springback Simulation in Rubber Diaphragm Forming of Aircraft U-Shaped Parts Based on Autoform
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Saturation-type hardening equation used to describe flow stress of 2024-O aluminium alloy in the simulation.

# Key facts

- For 2024-O aluminium the saturation stress was 533.8 MPa, initial yield stress 143.9 MPa, and fitted constants a = 6.98 and p = 0.934 (p > 0).[^R0354]

# Equations

- $\sigma = \sigma_{sat} - (\sigma_{sat} - \sigma_0)\exp(-a\varepsilon^{p})$ — Flow stress as function of plastic strain: sigma_sat is saturation stress, sigma_0 initial yield stress, a and p fitted constants; the exponential form is reconstructed from the standard Hockett-Sherby law because the source rendering is garbled.[^R0354]

# Related concepts

- [2024-O aluminium alloy](/plasticity/2024-o-aluminium-alloy.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)

[^R0354]: Research on Springback Simulation in Rubber Diaphragm Forming of Aircraft U-Shaped Parts Based on Autoform (2025), p. 5
