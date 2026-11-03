---
type: Model
title: efficientnet backbone
description: EfficientNet encoder using inverted residual blocks and uniform scaling of width, depth and resolution; B0, B3 and B7 were compared.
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

EfficientNet encoder using inverted residual blocks and uniform scaling of width, depth and resolution; B0, B3 and B7 were compared.

# Key facts

- EfficientNet uses inverted residual blocks to reduce parameters and a compound scaling of network width, depth and resolution.[^R0114]
- EfficientNet-B7 gave the best F1-score (0.719) and IoU (0.561) on the test set, about 3.3% F1 better than EfficientNet-B3.[^R0114]
- Even the light EfficientNet-B0 backbone gave about 5% higher IoU and F1 than ResNet-50 with the weighted loss.[^R0114]

# Related concepts

- [UNet architecture](/process_design_simulation/unet-architecture.md)

[^R0114]: Inspection of surface defects in metal processing industry using UNet-based architectures (2023), p. 4, 8, 9
