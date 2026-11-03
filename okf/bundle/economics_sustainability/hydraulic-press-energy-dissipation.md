---
type: Model
title: hydraulic press energy dissipation
description: Analytical approach that divides a hydraulic press into six energy-conversion units and sums each unit's losses to find where energy is wasted in a press cycle.
tags: []
sources:
- id: R0539
  resource: /references/R0539.md
  title: Analytical energy dissipation in large and medium-sized hydraulic press
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Analytical approach that divides a hydraulic press into six energy-conversion units and sums each unit's losses to find where energy is wasted in a press cycle.

# Key facts

- A hydraulic press is a closed energy conversion chain running electric energy to mechanical energy to hydraulic energy to deformation energy.[^R0539]
- The traditional functional split of a hydraulic system into power supply, control, executive and auxiliary units is replaced by a six-part split based on each unit's energy conversion type, because the functional split is not suited to energy-flow analysis.[^R0539]
- In a 2000-ton large sheet stamping press cycle the total input energy was about 5248 kJ, of which the sheet forming work was only about 352 kJ, giving an overall energy utilisation of about 7%.[^R0539]
- Measured and calculated input energy per stage agreed with an average deviation of 4.46 percent, which the authors used to support the method.[^R0539]

# Equations

- $E=\sum_{i=1}^{z}\left(\sum_j \int_{t_{i-1}}^{t_i} P^w_{j}\,dt+\int_{t_{i-1}}^{t_i}P_{metal\ forming}(F,v)\,dt\right)$ — Total electrical energy E over z operating stages equals the sum of unit energy losses P^w integrated over time plus the forming energy; F is forming force, v is ram speed, t time.[^R0539]

# Related concepts

- [electric motor efficiency](/economics_sustainability/electric-motor-efficiency.md)
- [hydraulic pump efficiency](/economics_sustainability/hydraulic-pump-efficiency.md)
- [throttling loss](/economics_sustainability/throttling-loss.md)
- [hydraulic cylinder efficiency](/economics_sustainability/hydraulic-cylinder-efficiency.md)
- [load and drive mode matching](/economics_sustainability/load-and-drive-mode-matching.md)
- [energy storage accumulator](/economics_sustainability/energy-storage-accumulator.md)

[^R0539]: Analytical energy dissipation in large and medium-sized hydraulic press (2015), p. 1, 2, 3, 4, 6
