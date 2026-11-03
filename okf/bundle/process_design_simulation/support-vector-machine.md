---
type: Model
title: support vector machine
description: Supervised classifier that finds a maximum-margin separating hyperplane, using kernel functions for non-linear data; used to classify surface roughness from images.
tags: []
sources:
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Supervised classifier that finds a maximum-margin separating hyperplane, using kernel functions for non-linear data; used to classify surface roughness from images.

# Key facts

- The SVM separating hyperplane is defined by w^T x + b = 0 and the margin is maximized with slack variables weighted by a balancing factor C.[^R0550]
- For SPIF surface photographs, the best classifier was an SVM with quadratic kernel (Model 141) reaching 69.4% accuracy for average roughness Ra with three classes.[^R0550]
- An SVM with cubic kernel predicted average primary surface roughness with about 80% precision and recall in all classes.[^R0550]

# Equations

- $w^{T} \cdot x_i + b = 0$ — separating hyperplane; w normal vector, b intercept, x_i sample vector, T transpose[^R0550]
- $\Phi(x) = \frac{1}{2}\|w\|^2 + C \sum_{i} \xi_i$ — SVM objective to minimise: margin term plus penalty on slack variables xi_i weighted by C[^R0550]

# Related concepts

- [machine learning surface roughness prediction](/testing_characterisation/machine-learning-surface-roughness-prediction.md)
- [surface roughness](/quality_defects/surface-roughness.md)

[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 76, 78, 79
