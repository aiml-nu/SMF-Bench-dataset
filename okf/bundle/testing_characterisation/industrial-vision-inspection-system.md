---
type: Equipment
title: industrial vision inspection system
description: A hardware-software setup combining an industrial camera, a controllable light source and a graphical interface for real-time defect detection on a moving or static metal plate.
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

A hardware-software setup combining an industrial camera, a controllable light source and a graphical interface for real-time defect detection on a moving or static metal plate.

# Key facts

- The referenced system combines an industrial camera, a controllable light source, a metal plate under test and visual detection software to perform fully automated defect detection.[^R0115]
- The interface, built with PyQt5, lets the operator adjust confidence and IoU thresholds in real time, load images or camera data, and save detection results and defect counts.[^R0115]
- The system was validated on a self-made dataset with six defect types (crescent gap, water spot, oil spot, inclusion, rolled pit and crease), with crease detected at 0.92 confidence.[^R0115]

# Related concepts

- [metal surface defect detection](/quality_defects/metal-surface-defect-detection.md)
- [knowledge distillation](/process_design_simulation/knowledge-distillation.md)

[^R0115]: Lightweight metal surface defect detection algorithm based on pruning and knowledge distillation (2026), p. 16, 17
