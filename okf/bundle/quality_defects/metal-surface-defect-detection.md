---
type: Test Method
title: metal surface defect detection
description: Automated detection and classification of surface defects on metal products, such as strip or plate, using object detection models on images from industrial cameras.
tags: []
sources:
- id: R0115
  resource: /references/R0115.md
  title: Lightweight metal surface defect detection algorithm based on pruning and knowledge distillation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Automated detection and classification of surface defects on metal products, such as strip or plate, using object detection models on images from industrial cameras.

# Key facts

- The referenced GC10-DET benchmark covers ten typical metal surface defect types, including punching, water spot and silk spot, and is used for training and evaluating detectors.[^R0115]
- Object detection models for metal surface defects are hard to deploy on industrial edge devices because high-accuracy models have many parameters, high FLOPs and slow inference.[^R0115]
- Compressed models tend to lose accuracy on tiny defects, complex textures and noisy images, which is the main difficulty for lightweight defect detection.[^R0115]

# Related concepts

- [mean average precision](/testing_characterisation/mean-average-precision.md)
- [filter pruning](/process_design_simulation/filter-pruning.md)
- [knowledge distillation](/process_design_simulation/knowledge-distillation.md)
- [industrial vision inspection system](/testing_characterisation/industrial-vision-inspection-system.md)

[^R0115]: Lightweight metal surface defect detection algorithm based on pruning and knowledge distillation (2026), p. 1, 2, 3, 17
