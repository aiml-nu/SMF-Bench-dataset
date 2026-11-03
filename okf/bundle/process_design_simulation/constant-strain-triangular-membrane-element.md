---
type: Model
title: constant strain triangular membrane element
description: Three-node triangular membrane element used in SHEET-3 where principal strains are constant and derived from side length changes.
tags: []
sources:
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Three-node triangular membrane element used in SHEET-3 where principal strains are constant and derived from side length changes.

# Key facts

- The triangular membrane element assumes constant principal strains and needs no shape functions or numerical integration, obtaining strains from side length changes over the time step.[^R0578]
- Principal strains are derived from the three side lengths; no principal directions or six general strain components are obtained from this formulation.[^R0578]

# Equations

- $\varepsilon_3 = -\varepsilon_1 - \varepsilon_2$ — Constant-volume condition giving the thickness strain from the two in-plane principal strains.[^R0578]

# Related concepts

- [membrane element](/process_design_simulation/membrane-element.md)
- [effective strain](/plasticity/effective-strain.md)

[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 10
