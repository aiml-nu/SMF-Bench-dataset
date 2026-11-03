---
type: Model
title: jensen-shannon divergence
description: Symmetric, bounded divergence between probability distributions used as the training measure for FLD category prediction.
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

Symmetric, bounded divergence between probability distributions used as the training measure for FLD category prediction.

# Key facts

- Jensen-Shannon divergence is symmetric and bounded between 0 and 1, which gives more stable training with weighted classes than the asymmetric Kullback-Leibler divergence.[^R0069]
- The loss is taken as the negative logarithm of one minus the divergence times the class weight, so the loss approaches zero for perfect prediction and grows without bound as the divergence approaches 1.[^R0069]

# Equations

- $JS(P\|Q)=\frac{1}{2}KL(P\|M)+\frac{1}{2}KL(Q\|M), \quad M=\frac{1}{2}(P+Q)$ — Jensen-Shannon divergence between distributions P and Q, with M the mixture distribution[^R0069]
- $\mathcal{L}(y,\hat{y})=-\log(1-JS(y,\hat{y}))\cdot w$ — Training loss: negative log of one minus the divergence between true and predicted FLD category distributions, scaled by class weight w[^R0069]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0069]: A Comprehensive Benchmark Dataset for Sheet Metal Forming: Advancing Machine Learning and Surrogate Modelling in Process Simulations (2025), p. 4, 5
