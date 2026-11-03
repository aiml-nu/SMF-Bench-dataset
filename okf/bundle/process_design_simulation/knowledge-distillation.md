---
type: Operation
title: knowledge distillation
description: Knowledge distillation trains a compact student network to reproduce a larger teacher's outputs and intermediate features to recover accuracy lost by compression.
tags:
- knowledge-distillation
- model-compression
- pruning
- teacher-student
- object-detection
- yolov8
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
Knowledge distillation trains a compact student network to reproduce the outputs and intermediate features of a larger teacher network. In the referenced pruning setting, the unpruned model serves as teacher and the pruned model as student, so that accuracy lost by compression is recovered. The approach combines feature-level and detection-head-level distillation losses.

# Key facts

### Recovery of accuracy
- In the referenced BFCD-KD method, the unpruned SAF-YOLOv8n is the teacher and the pruned model is the student; combined distillation recovered the pruned model's mAP@0.50 to 70.6%, only 0.2 points below the unpruned model. [^R0115]
- Feature-based Mimic distillation alone raised the 50%-pruned model's mAP@0.50 from 67.5% to 70.1%, while detection-head distillation alone raised it to 68.4%. [^R0115]

### Classification loss choice
- Softmax with KL divergence assumes mutually exclusive classes, so it does not suit detectors that use independent Sigmoid outputs per class. The referenced work therefore uses binary cross-entropy distillation. [^R0115]

### Sample weighting
- With equal-weight distillation, the many easy background samples produce small gradients that can overwhelm the gradients from hard samples. The referenced work weights each sample by an exponential function of the absolute difference between teacher and student probabilities. [^R0115]

### Feature normalization
- The referenced feature distillation normalizes the squared feature-map difference by the total element count of each layer, which keeps the loss magnitude stable across feature maps of different scales. [^R0115]

# Equations
- Mimic feature distillation loss over $K$ aligned layers: $\mathcal{L}_{Mimic}=\sum_{i=1}^{K}\frac{1}{N_i C_i H_i W_i}\left\|\mathbf{F}^{T}_{i}-\mathbf{F}^{S}_{i}\right\|_F^2$, where $\mathbf{F}^{T}_{i}$ and $\mathbf{F}^{S}_{i}$ are teacher and student feature maps of size $N \times C \times H \times W$, and the squared Frobenius norm is averaged over all elements. [^R0115]
- Total distillation loss: $\mathcal{L}_{total}=\alpha_1\mathcal{L}^{dis}_{cls}+\alpha_2\mathcal{L}^{dis}_{loc}$, where $\alpha_1$ and $\alpha_2$ weight the classification and localization distillation losses (both set to 1.0 in the experiments). [^R0115]

# Practical guidance
- Use binary cross-entropy rather than softmax with KL divergence for detectors with independent per-class Sigmoid outputs. [^R0115]
- Weight samples by an exponential function of the teacher-student probability difference so that hard samples are not overwhelmed by easy background samples. [^R0115]
- Normalize feature distillation loss by element count per layer to keep loss magnitudes comparable across scales. [^R0115]

# Related concepts

- [filter pruning](/process_design_simulation/filter-pruning.md)
- [mean average precision](/testing_characterisation/mean-average-precision.md)

[^R0115]: Lightweight metal surface defect detection algorithm based on pruning and knowledge distillation (2026), p. 4, 7, 8, 9, 10, 13, 15
