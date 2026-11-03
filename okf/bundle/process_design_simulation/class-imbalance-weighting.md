---
type: Operation
title: class imbalance weighting
description: Weighting of category losses by inverse occurrence so rare but critical classes such as cracks are not ignored by the classifier.
tags: []
sources:
- id: R0069
  resource: /references/R0069.md
  title: 'A Comprehensive Benchmark Dataset for Sheet Metal Forming: Advancing Machine Learning and Surrogate Modelling in Process Simulations'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Weighting of category losses by inverse occurrence so rare but critical classes such as cracks are not ignored by the classifier.

# Key facts

- Class weights are computed as the inverse of each category's occurrence frequency over the whole dataset to counter imbalance, which is critical for rare cases such as cracks.[^R0069]
- Weighted loss causes spikes in test loss early in training, but these did not affect learning in later epochs.[^R0069]

# Equations

- $w_i = 1 / f(y_i)$ — Weight for FLD category i, where f(y_i) is the occurrence of that category across the dataset[^R0069]

# Related concepts

- [jensen-shannon divergence](/process_design_simulation/jensen-shannon-divergence.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0069]: A Comprehensive Benchmark Dataset for Sheet Metal Forming: Advancing Machine Learning and Surrogate Modelling in Process Simulations (2025), p. 4, 5
