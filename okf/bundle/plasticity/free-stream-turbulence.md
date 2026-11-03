---
type: Phenomenon
title: free stream turbulence
description: Background turbulence in the incoming flow; increasing its intensity typically delays stall and increases maximum lift at low Reynolds number, modelled here by a moving average method.
tags: []
sources:
- id: R0371
  resource: /references/R0371.md
  title: Strain Hardening in Aerospace Alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Background turbulence in the incoming flow; increasing its intensity typically delays stall and increases maximum lift at low Reynolds number, modelled here by a moving average method.

# Key facts

- Increasing free stream turbulence intensity delays stall and increases maximum lift coefficient in reported low Reynolds number studies.[^R0371]
- A nominal turbulence intensity of 0.18 percent was used for DNS cases because the experimental free stream level was unknown.[^R0371]
- Free stream turbulence is modelled as a first-order moving average synthetic time series with zero skewness, fitted to the second and fourth moments of measured histograms.[^R0371]

# Equations

- $f_{fst,t}=\alpha e_t+\beta e_{t-1}$ — Moving average synthetic free stream disturbance from Gaussian random values e_t at time t and t-1; alpha and beta are model coefficients fitted to experimental moments.[^R0371]
- $\langle e_t^2\rangle = 2\sigma^2$ — Second central moment of the Gaussian increment with standard deviation sigma.[^R0371]

# Related concepts

- [low reynolds number aerodynamics](/plasticity/low-reynolds-number-aerodynamics.md)
- [laminar separation bubble](/formability_failure/laminar-separation-bubble.md)

[^R0371]: Strain Hardening in Aerospace Alloys (2015), p. 21, 25, 26, 30
