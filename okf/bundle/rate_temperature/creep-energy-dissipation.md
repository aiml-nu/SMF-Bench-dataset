---
type: Phenomenon
title: creep energy dissipation
description: Inelastic creep and viscoplastic deformation dissipate energy; the dissipation rate density equals stress times creep strain rate.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Inelastic creep and viscoplastic deformation dissipate energy; the dissipation rate density equals stress times creep strain rate.

# Key facts

- The creep dissipation rate density (W/m3) is the stress tensor contracted with the creep strain-rate tensor.[^R0077]
- Total dissipated energy in a volume is obtained by integrating the dissipation density over the volume; with many creep sub-nodes the cumulative creep strain rate is used.[^R0077]

# Equations

- $\dot{W}_{cdr}=\sigma:\dot{\varepsilon}_{cr}$ — Creep dissipation rate density; sigma stress tensor, epsilon_cr creep strain rate tensor.[^R0077]

# Related concepts

- [chaboche viscoplastic model](/rate_temperature/chaboche-viscoplastic-model.md)
- [norton creep law](/rate_temperature/norton-law.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 334
