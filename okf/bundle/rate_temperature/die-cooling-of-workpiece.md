---
type: Phenomenon
title: die cooling of workpiece
description: Heat flows from a hot workpiece into colder dies, so workpiece temperature decays exponentially toward die temperature.
tags: []
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Heat flows from a hot workpiece into colder dies, so workpiece temperature decays exponentially toward die temperature.

# Key facts

- Workpiece temperature decays exponentially from its initial value toward die temperature, with a rate governed by the interface heat transfer coefficient, density, heat capacity and plate thickness.[^R0317]
- In hot forming dies are initially colder than the workpiece, while in cold forming the workpiece heats up during forming and then loses heat to the colder die.[^R0317]

# Equations

- $T = T_1 + (T_0 - T_1)\exp\left(-\frac{\alpha t}{c\rho h}\right)$ — Plate temperature vs time; T0 initial, T1 die temperature, alpha heat transfer coefficient, c heat capacity, rho density, h plate thickness[^R0317]

# Related concepts

- [heat transfer coefficient](/rate_temperature/heat-transfer-coefficient.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 174, 175, 176
