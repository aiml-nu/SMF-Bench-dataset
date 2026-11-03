---
type: Model
title: UNet architecture
description: U-shaped encoder-decoder fully convolutional network with skip connections used for pixel-level defect segmentation.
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

U-shaped encoder-decoder fully convolutional network with skip connections used for pixel-level defect segmentation.

# Key facts

- UNet has a contraction (encoder) path of convolution and pooling layers and an expansion (decoder) path of transposed convolutions, linked by skip connections that copy and concatenate features.[^R0114]
- Original UNet performed poorly on the metal defect dataset when trained from scratch without pre-trained weights, reaching an IoU of 0.061 with binary cross entropy loss.[^R0114]
- Using ResNet or EfficientNet encoders pretrained on ImageNet as UNet backbones significantly improves convergence and performance.[^R0114]

# Related concepts

- [residual network backbone](/process_design_simulation/residual-network-backbone.md)
- [efficientnet backbone](/process_design_simulation/efficientnet-backbone.md)
- [skip connection](/process_design_simulation/skip-connection.md)
- [segmentation loss function](/process_design_simulation/segmentation-loss-function.md)

[^R0114]: Inspection of surface defects in metal processing industry using UNet-based architectures (2023), p. 4, 8
