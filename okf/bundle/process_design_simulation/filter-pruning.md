---
type: Operation
title: filter pruning
description: Filter pruning removes whole convolutional filters (output channels) judged redundant, typically scored by L1-norm, and then fine-tunes the network to recover accuracy.
tags:
- pruning
- cnn
- l1-norm
- model compression
- fine-tuning
- structured pruning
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
Filter pruning is a structured compression method for convolutional networks that removes whole filters (output channels) judged redundant. The filter is the basic unit of pruning, and its importance is scored by its L1-norm. After low-norm filters are removed, the network is fine-tuned to alleviate accuracy loss [^R0115].

# Key facts

### Ranking scope
- Local L1-norm pruning ranks and removes filters independently within each layer using a layer-wise ratio. This keeps the structural proportion between layers but may keep filters with low global importance [^R0115].
- Global L1-norm pruning ranks filters across all target layers against one global threshold set by a preset global pruning ratio. It can remove more filters from layers where they are less important [^R0115].

### Structural consistency
- When a filter is removed, the matching input channels of the following convolution layer must be deleted synchronously; otherwise tensor dimensions and forward propagation break [^R0115].

### Reported results
- In the referenced experiments, pruning the SAF-YOLOv8n model at 50% reduced parameters from 4.1e6 to 2.4e6 and FLOPs from 14.7e9 to 7.2e9 [^R0115].
- The same pruning lowered mAP@0.50 from 70.8% to 67.5% before distillation [^R0115].

### Layers usually excluded
- The referenced work skipped pruning of the detection head output convolution, the DFL layer, the multi-scale fusion weight layer, and the group normalization and channel compression layers in the feature reconstruction units [^R0115].
- These layers were skipped because pruning them breaks output dimension matching or weakens feature extraction for tiny defects [^R0115].

# Equations
- L1-norm importance of the j-th filter: $\|\mathbf{w}_j\|_1=\sum_{c=1}^{C_{in}}\sum_{p=1}^{k}\sum_{q=1}^{k}\left|w_{j,c,p,q}\right|$ [^R0115], where $\mathbf{w}_j$ is the j-th filter, $w_{j,c,p,q}$ is its weight at input channel c and kernel position (p,q), $C_{in}$ is the number of input channels, and $k$ is the kernel size.

# Practical guidance
- Remove the matching input channels of the following convolution layer whenever a filter is pruned [^R0115].
- Fine-tune after pruning to recover accuracy [^R0115].
- Avoid pruning the detection head output convolution, the DFL layer, the multi-scale fusion weight layer, and the group normalization and channel compression layers in feature reconstruction units, especially where tiny-defect features matter [^R0115].

# Related concepts

- [knowledge distillation](/process_design_simulation/knowledge-distillation.md)

[^R0115]: Lightweight metal surface defect detection algorithm based on pruning and knowledge distillation (2026), p. 6, 7, 11, 12
