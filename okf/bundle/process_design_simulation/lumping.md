---
type: Operation
title: lumping
description: Approximation making the mass matrix diagonal by summing each row onto the diagonal, enabling explicit time integration.
tags: []
sources:
- id: R0552
  resource: /references/R0552.md
  title: 'Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Approximation making the mass matrix diagonal by summing each row onto the diagonal, enabling explicit time integration.

# Key facts

- Mass matrix lumping sums the components along each row of the consistent mass matrix and places the sum on the diagonal, creating a diagonal matrix for explicit schemes.[^R0552]

# Equations

- $DM_{ij}=\delta_{ij}\sum_j M_{ij}$ — Lumped mass matrix diagonal entries from row sums of consistent mass matrix M[^R0552]

# Related concepts

- [explicit formulation](/process_design_simulation/explicit-formulation.md)

[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 6
