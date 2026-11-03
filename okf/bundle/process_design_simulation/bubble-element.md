---
type: Equipment
title: bubble element
description: Element enriched with a cubic bubble shape function that is zero on element sides and one at the centroid, adding only internal degrees of freedom useful for incompressible flow.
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

Element enriched with a cubic bubble shape function that is zero on element sides and one at the centroid, adding only internal degrees of freedom useful for incompressible flow.

# Key facts

- The bubble shape function for the triangle is a cubic polynomial, written as 27pqr, equal to 1 at the centroid and zero on the sides.[^R0582]
- The bubble element adds only internal degrees of freedom, which can be eliminated in most cases.[^R0582]

# Equations

- $N_m^0=27pqr$ — Cubic bubble shape function of the triangle in triangular coordinates p, q, r.[^R0582]

# Related concepts

- [mini-element](/process_design_simulation/mini-element.md)
- [incompressibility](/process_design_simulation/incompressibility.md)

[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 5
