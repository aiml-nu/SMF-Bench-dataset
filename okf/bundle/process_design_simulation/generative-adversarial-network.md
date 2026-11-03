---
type: Model
title: generative adversarial network
description: Adversarial generator-discriminator pair; the conditional variant (cGAN) with a PatchGAN discriminator gave the best image reconstruction in the cascaded network.
tags: []
sources:
- id: R0274
  resource: /references/R0274.md
  title: Tool path planning of consecutive free-form sheet metal stamping with deep learning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Adversarial generator-discriminator pair; the conditional variant (cGAN) with a PatchGAN discriminator gave the best image reconstruction in the cascaded network.

# Key facts

- In the cascaded study, cGAN had the highest mean intersection over union on training and test sets among six image reconstruction models.[^R0274]
- The PatchGAN discriminator classifies each 18 by 36 pixel patch as real or fake.[^R0274]

# Equations

- $IoU=\frac{TP}{FN+TP+FP}$ — Intersection over union for the workpiece class; TP, FP, FN are true positive, false positive and false negative pixel counts.[^R0274]

# Related concepts

- [deep learning](/process_design_simulation/deep-learning.md)
- [convolutional neural network](/process_design_simulation/convolutional-neural-network.md)

[^R0274]: Tool path planning of consecutive free-form sheet metal stamping with deep learning (), p. 22, 29, 30
