---
type: Property
title: mean average precision
description: Standard accuracy metric for object detection defined from precision, recall and per-class average precision, evaluated at IoU thresholds.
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

Standard accuracy metric for object detection defined from precision, recall and per-class average precision, evaluated at IoU thresholds.

# Key facts

- Average precision is the area under the precision-recall curve, and mAP is the mean of the per-class average precisions over N classes.[^R0115]
- mAP@0.50 is the mean AP at an IoU threshold of 0.50, while mAP@0.50:0.95 averages AP over IoU thresholds from 0.50 to 0.95 in steps of 0.05, so it is the stricter localization measure.[^R0115]

# Equations

- $P=\frac{TP}{TP+FP},\quad R=\frac{TP}{TP+FN}$ — Precision and recall, where TP, FP and FN are true positives, false positives and false negatives.[^R0115]
- $mAP=\frac{1}{N}\sum_{i=1}^{N}AP_i,\quad AP=\int_0^1 P(R)\,dR$ — Mean average precision over N classes, where AP_i is the average precision of class i and AP is the area under the precision-recall curve.[^R0115]

# Related concepts

- [metal surface defect detection](/quality_defects/metal-surface-defect-detection.md)

[^R0115]: Lightweight metal surface defect detection algorithm based on pruning and knowledge distillation (2026), p. 10, 11
