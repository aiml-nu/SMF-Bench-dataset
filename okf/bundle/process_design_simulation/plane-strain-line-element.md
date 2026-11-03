---
type: Model
title: plane-strain line element
description: Simplest section analysis element for two-dimensional sheet forming, using logarithmic strain from current and initial lengths.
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

Simplest section analysis element for two-dimensional sheet forming, using logarithmic strain from current and initial lengths.

# Key facts

- The longitudinal logarithmic strain increment of a plane-strain line element is the natural log of the ratio of current to previous length.[^R0578]

# Equations

- $\Delta\varepsilon_1 = \ln(l/L)$ — Strain increment where l is the current element length and L the previous element length.[^R0578]

# Related concepts

- [effective strain](/plasticity/effective-strain.md)

[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 6
