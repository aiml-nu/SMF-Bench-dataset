---
type: Property
title: root mean square deviation
description: Global error measure of reconstruction accuracy computed over all mesh nodes, used to assess and drive convergence.
tags: []
sources:
- id: R0521
  resource: /references/R0521.md
  title: Predicting Sheet-Metal Part Form Deviation Using Discrete Inspection Points
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Global error measure of reconstruction accuracy computed over all mesh nodes, used to assess and drive convergence.

# Key facts

- The RMS reconstruction error is the square root of the mean of squared nodal errors over all N mesh nodes.[^R0521]
- Final RMS values are reported as the average over the last three iterations to reduce the influence of iteration-to-iteration fluctuations.[^R0521]

# Equations

- $\Delta_i = u_i^{rec} - u_i^{scan}$ — Reconstruction error at node i: reconstructed displacement minus scanned deviation offset.[^R0521]
- $RMS = \sqrt{\frac{1}{N}\sum_i \Delta_i^2}$ — Root mean square of nodal errors over N mesh nodes.[^R0521]

# Related concepts

- [adaptive greedy constraint node selection](/process_design_simulation/adaptive-greedy-constraint-node-selection.md)
- [sparse inspection point reconstruction](/testing_characterisation/sparse-inspection-point-reconstruction.md)

[^R0521]: Predicting Sheet-Metal Part Form Deviation Using Discrete Inspection Points (2026), p. 4, 5
