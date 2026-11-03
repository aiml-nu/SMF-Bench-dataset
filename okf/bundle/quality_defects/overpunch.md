---
type: Defect
title: overpunch
description: Excessive local forming where the K value exceeds the upper forming threshold after a punch, caused by too large a stroke or accumulated curvature effects.
tags: []
sources:
- id: R0266
  resource: /references/R0266.md
  title: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Excessive local forming where the K value exceeds the upper forming threshold after a punch, caused by too large a stroke or accumulated curvature effects.

# Key facts

- In the virtual environment study, a mere 0.1 mm increase in stroke near a pre-deformed region shifted nearby K values by about 0.007 mm^-1 and caused overpunch.[^R0266]
- Overpunch and short punch are measured against K thresholds; the learned models sometimes produced multiple overpunches, and good goal achievement did not guarantee good dimensional accuracy.[^R0266]
- Small strokes are assigned near the lower forming threshold to prevent overpunch.[^R0266]

# Related concepts

- [tool path planning](/process_design_simulation/tool-path-planning.md)
- [curvature prediction error](/plasticity/curvature-prediction-error.md)
- [forming goal achievement](/process_design_simulation/forming-goal-achievement.md)

[^R0266]: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning (2024), p. 18, 21, 22, 25
