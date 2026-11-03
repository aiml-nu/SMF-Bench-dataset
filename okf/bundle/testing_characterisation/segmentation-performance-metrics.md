---
type: Test Method
title: segmentation performance metrics
description: Pixel-level precision, recall, F1-score (equal to Dice coefficient) and intersection over union used to evaluate defect localisation.
tags: []
sources:
- id: R0114
  resource: /references/R0114.md
  title: Inspection of surface defects in metal processing industry using UNet-based architectures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Pixel-level precision, recall, F1-score (equal to Dice coefficient) and intersection over union used to evaluate defect localisation.

# Key facts

- F1-score is equivalent to the Dice coefficient; a higher Dice score means greater overlap between prediction and ground truth.[^R0114]
- Results on the test set are reported at pixel level, comparing predicted masks to ground truth masks.[^R0114]

# Equations

- $IoU = \frac{TP}{TP + FP + FN}$ — Intersection over union, with TP, FP, FN the true positive, false positive and false negative pixel counts.[^R0114]

# Related concepts

- [segmentation loss function](/process_design_simulation/segmentation-loss-function.md)

[^R0114]: Inspection of surface defects in metal processing industry using UNet-based architectures (2023), p. 4, 5, 7, 8
