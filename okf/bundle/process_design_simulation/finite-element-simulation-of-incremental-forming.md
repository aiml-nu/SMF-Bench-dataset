---
type: Model
title: finite element simulation of incremental forming
description: Numerical modelling of SPIF; solid-shell elements balance accuracy and cost, while adaptive remeshing and subcycling cut CPU time.
tags: []
sources:
- id: R0447
  resource: /references/R0447.md
  title: 'Single point incremental forming: state-of-the-art and prospects'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Numerical modelling of SPIF; solid-shell elements balance accuracy and cost, while adaptive remeshing and subcycling cut CPU time.

# Key facts

- Shell elements cannot accurately predict through-thickness 3D stress and strain fields, whereas a single solid-shell element layer is a valid compromise between accuracy and computational load.[^R0447]
- Adaptive mesh refinement near the tool reduced CPU time by about 50% in SPIF simulations, and subcycling with a time step factor of 10 reduced it by up to 75% at the cost of about 25% error in von Mises stress.[^R0447]
- Simulation of a simple 45 degree cone in the NUMISHEET 2014 benchmark took from 5h40min on 8 cores to 30 days on 4 cores depending on mesh and strategy choices.[^R0447]
- Voce isotropic hardening (originally developed for aluminium) with a brick element and clamping pressure model gave the most accurate SPIF force predictions; kinematic Armstrong-Frederick hardening may be needed for some materials.[^R0447]

# Related concepts

- [hardening law](/hardening_microstructure/hardening-law.md)

[^R0447]: Single point incremental forming: state-of-the-art and prospects (2018), p. 16, 17, 19, 20, 26
