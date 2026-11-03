---
type: Operation
title: binary image representation
description: Converting workpiece coordinates into a binary pixel image so that convolutional networks can learn shape features; here 288 by 576 pixels at 0.2 mm spacing.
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

Converting workpiece coordinates into a binary pixel image so that convolutional networks can learn shape features; here 288 by 576 pixels at 0.2 mm spacing.

# Key facts

- Workpiece coordinates were mapped to a 288 by 576 binary pixel matrix with a 0.2 mm pixel spacing, setting pixels on the outer surface and interior nodes to one.[^R0274]
- Rather than feeding raw coordinates, converting geometry into images exploits the success of CNNs at localising features.[^R0274]

# Related concepts

- [convolutional neural network](/process_design_simulation/convolutional-neural-network.md)
- [deep learning](/process_design_simulation/deep-learning.md)

[^R0274]: Tool path planning of consecutive free-form sheet metal stamping with deep learning (), p. 10, 11
