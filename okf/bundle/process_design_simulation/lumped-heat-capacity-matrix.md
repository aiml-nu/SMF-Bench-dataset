---
type: Operation
title: lumped heat capacity matrix
description: Replacing the consistent heat capacity matrix with a diagonal matrix to suppress spurious temperature oscillations in transient heat conduction.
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

Replacing the consistent heat capacity matrix with a diagonal matrix to suppress spurious temperature oscillations in transient heat conduction.

# Key facts

- A consistent Galerkin heat solution with a coarse mesh and large heat flux shows nonphysical temperature oscillations even with exact time integration.[^R0582]
- Lumping the heat capacity matrix completely suppresses the spatial oscillation in the one-element example, but accuracy can be lost when elements are refined compared with the consistent formulation.[^R0582]
- Classical quadratic shape functions are unsuitable for lumping; modified shape functions are needed so that lumped end-node and midside-node terms are consistent after assembly.[^R0582]

# Equations

- $C^L_{ij}=\delta_{ij}\sum_k C_{ik}$ — Lumped heat capacity matrix: diagonal entries are row sums of the consistent matrix C.[^R0582]

# Related concepts

- [time integration of heat equation](/process_design_simulation/time-integration-of-heat-equation.md)
- [heat conduction](/process_design_simulation/heat-conduction.md)

[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 19, 20, 21, 22, 23
