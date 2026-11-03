---
type: Model
title: siamese network
description: Twin-branch neural network with shared weights trained on pairs or triplets of inputs to learn a similarity measure.
tags: []
sources:
- id: R0052
  resource: /references/R0052.md
  title: 'Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Twin-branch neural network with shared weights trained on pairs or triplets of inputs to learn a similarity measure.

# Key facts

- The numerical approach trains a contrastive-loss Siamese network on pairs labelled similar (Y=0) or dissimilar (Y=1), using Euclidean distance between L2-normalised outputs.[^R0052]
- The image-based approach uses a DenseNet backbone with triplet loss and a margin of 1, which penalises cases where the anchor-negative distance is not larger than the anchor-positive distance by the margin.[^R0052]

# Equations

- $D_W(X_1,X_2)=\lVert f(X_1)-f(X_2)\rVert_2$ — Euclidean distance between the normalised network embeddings of two inputs[^R0052]
- $L(W,\alpha,X_A,X_P,X_N)=\max(D(X_A,X_P)-D(X_A,X_N)+\alpha,0)$ — Triplet loss: anchor-positive distance minus anchor-negative distance plus margin alpha, floored at zero; alpha is the margin (1 in this work)[^R0052]

# Related concepts

- [convolutional neural network](/process_design_simulation/convolutional-neural-network.md)

[^R0052]: Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach (2023), p. 6, 7, 9
