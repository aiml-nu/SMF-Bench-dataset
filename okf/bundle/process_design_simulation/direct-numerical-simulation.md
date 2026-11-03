---
type: Model
title: direct numerical simulation
description: Time-accurate solution of the Navier-Stokes equations resolving all scales, used here for low Reynolds number airfoil flows with compact schemes.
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

Time-accurate solution of the Navier-Stokes equations resolving all scales, used here for low Reynolds number airfoil flows with compact schemes.

# Key facts

- Direct numerical simulation of AG24 airfoil flow was run at Reynolds numbers 60,000 and 400,000 with and without free stream turbulence.[^R0371]
- Stream function and vorticity formulation avoids explicit pressure computation and satisfies mass conservation in the full domain.[^R0371]

# Equations

- $Re=\frac{U c}{\nu}$ — Chord-based Reynolds number, with U free stream speed, c airfoil chord and nu kinematic viscosity.[^R0371]

# Related concepts

- [low reynolds number aerodynamics](/plasticity/low-reynolds-number-aerodynamics.md)
- [free stream turbulence](/plasticity/free-stream-turbulence.md)

[^R0371]: Strain Hardening in Aerospace Alloys (2015), p. 20, 22, 26
