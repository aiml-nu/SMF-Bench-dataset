---
type: Equation
title: segmentation loss function
description: 'Loss functions for pixel-wise defect segmentation: binary cross entropy, dice loss and their weighted combination.'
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

Loss functions for pixel-wise defect segmentation: binary cross entropy, dice loss and their weighted combination.

# Key facts

- A weighted combination of binary cross entropy and dice loss with weights 0.05 and 0.95 gave performance gains for most experiments.[^R0114]
- Dice loss gave better results than binary cross entropy when training EffUNet-B0 and B3, while the weighted combination improved UNet, Res50-UNet, EffUNet-B3 and B7.[^R0114]
- For EffUNet-B3 the weighted loss improved F1 by 1.7% and IoU by 1.9% over the alternatives.[^R0114]

# Equations

- $L_{bce} = -\sum_{i=1}^{n}\left(y_i\log(p_i)+(1-y_i)\log(1-p_i)\right)$ — Binary cross entropy over n pixels, with y_i the ground truth label in {0,1} and p_i the predicted defect probability.[^R0114]
- $L_{dice} = 1 - \frac{2\sum_{i=1}^{n} p_i y_i}{\sum_{i=1}^{n} p_i^2 + \sum_{i=1}^{n} y_i^2}$ — Dice loss; overlap-based loss where higher overlap between prediction and ground truth lowers the loss.[^R0114]
- $L_{wbd} = w_1 L_{bce} + w_2 L_{dice}$ — Weighted combined loss, with w1 = 0.05 and w2 = 0.95 in the experiments.[^R0114]

# Related concepts

- [UNet architecture](/process_design_simulation/unet-architecture.md)
- [segmentation performance metrics](/testing_characterisation/segmentation-performance-metrics.md)

[^R0114]: Inspection of surface defects in metal processing industry using UNet-based architectures (2023), p. 7, 8, 9
