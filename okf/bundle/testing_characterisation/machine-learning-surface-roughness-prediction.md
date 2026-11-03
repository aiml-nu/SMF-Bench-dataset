---
type: Operation
title: machine learning surface roughness prediction
description: Use of supervised classifiers trained on images or process data to predict surface roughness of incrementally formed parts without contact measurement.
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

Use of supervised classifiers trained on images or process data to predict surface roughness of incrementally formed parts without contact measurement.

# Key facts

- Photographs of twenty-one SPIF parts were used as inputs to classifiers to estimate surface finish without knowing the manufacturing conditions.[^R0550]
- Images were classified into three Ra classes: A from 0.495 to 0.799 µm, B from 0.799 to 1.11 µm, and C from 1.11 to 2.81 µm; class imbalance and narrow roughness range reduced accuracy.[^R0550]
- Measurement error around 10 µm can cause incorrect class assignment, so instrument accuracy limits classifier performance.[^R0550]
- Five-fold cross validation was used because the number of training images was limited; holdout validation was used for larger datasets.[^R0550]

# Equations

- $F = \frac{2 \cdot Precision \cdot Recall}{Precision + Recall}$ — F-score, harmonic mean of precision and recall for classifier evaluation[^R0550]

# Related concepts

- [support vector machine](/process_design_simulation/support-vector-machine.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [confusion matrix](/testing_characterisation/confusion-matrix.md)

[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 71, 75, 76, 77, 78, 79
