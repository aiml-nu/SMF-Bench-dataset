---
type: Operation
title: time integration of heat equation
description: Second-order Dupont-type scheme for transient heat conduction using three time levels.
tags: []
sources:
- id: R0582
  resource: /references/R0582.md
  title: 'Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Second-order Dupont-type scheme for transient heat conduction using three time levels.

# Key facts

- The Dupont scheme is a second-order family used as a compromise among cost, implementation ease and efficiency, with parameters a=0.25 and g=1 in the text.[^R0582]

# Equations

- $C\cdot\frac{dT}{dt}+H\cdot T+F=0$ — Semidiscrete heat equation: C heat capacity matrix, H conductivity matrix, T nodal temperatures, F heat flux and source vector.[^R0582]

# Related concepts

- [lumped heat capacity matrix](/process_design_simulation/lumped-heat-capacity-matrix.md)
- [heat conduction](/process_design_simulation/heat-conduction.md)

[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 18, 19
