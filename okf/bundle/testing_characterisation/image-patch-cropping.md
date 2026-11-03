---
type: Operation
title: image patch cropping
description: Splitting high-resolution images into fixed-size overlapping patches with augmentation to create training data when defective samples are scarce.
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

Splitting high-resolution images into fixed-size overlapping patches with augmentation to create training data when defective samples are scarce.

# Key facts

- Patches of 384 by 384 pixels were cropped from high-resolution images using a shifting window with 25% overlap between consecutive patches.[^R0114]
- Augmentation with colour and geometric transformations was applied to avoid overfitting, because defective samples were limited; the dataset had 1494 training, 117 validation and 670 test patches.[^R0114]

# Related concepts

- [UNet architecture](/process_design_simulation/unet-architecture.md)
- [machine vision](/testing_characterisation/machine-vision.md)

[^R0114]: Inspection of surface defects in metal processing industry using UNet-based architectures (2023), p. 6
