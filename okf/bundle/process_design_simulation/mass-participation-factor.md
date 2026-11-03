---
type: Property
title: mass participation factor
description: Modal quantity indicating how strongly a mode responds to excitation in a given direction; squares summed over all modes approach the total mass.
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

Modal quantity indicating how strongly a mode responds to excitation in a given direction; squares summed over all modes approach the total mass.

# Key facts

- The sum of squared mass participation factors for a direction over all modes approaches the total mass of the model, so the factors show how well a selected set of modes represents the system mass.[^R0077]
- Mass participation factors require eigenvectors scaled with respect to the mass matrix, so that the mode shapes are orthonormal with respect to M.[^R0077]

# Equations

- $r_{ij} = U_i^T M d_j$ — Mass participation factor of mode i in direction j, where U_i is the mode shape, M the mass matrix and d_j the unit translation vector in direction j.[^R0077]
- $\sum_{i=1}^{n} r_{ij}^2 = m_{tot}$ — Sum over all modes of squared participation factors equals total mass m_tot.[^R0077]

# Related concepts

- [eigenfrequency analysis](/process_design_simulation/eigenfrequency-analysis.md)
- [modal superposition](/process_design_simulation/modal-superposition.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 37
