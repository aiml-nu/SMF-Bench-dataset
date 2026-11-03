---
type: Model
title: elastic-plastic constitutive model
description: Constitutive formulation representing elastic and plastic response, needed to predict springback but requiring small steps and 3-20 times more CPU than rigid-plastic.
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

Constitutive formulation representing elastic and plastic response, needed to predict springback but requiring small steps and 3-20 times more CPU than rigid-plastic.

# Key facts

- Elastic-plastic programs can predict springback, which is mainly an elastic bending effect on unloading.[^R0578]
- Elastic-plastic programs need roughly 3 to 20 times the CPU time of rigid-plastic programs for the same problem.[^R0578]

# Related concepts

- [springback](/springback_residual/springback.md)
- [rigid-plastic model](/plasticity/rigid-plastic-model.md)

[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 5
