---
type: Property
title: minimum roll diameter
description: The smallest roll diameter that still gives sufficient roll strength, based on shaft diameter, keyway height and minimum roll material thickness.
tags: []
sources:
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

The smallest roll diameter that still gives sufficient roll strength, based on shaft diameter, keyway height and minimum roll material thickness.

# Key facts

- The shaft diameter plus twice the keyway height plus the minimum roll material thickness sets the minimum roll diameter for sufficient roll strength.[^R0490]
- Minimum roll wall thickness between keyway and roll surface depends on formed material thickness and yield strength; for mild steel it is about 0.3 to 0.4 in. for material up to 0.075 in. thick and up to 0.75 to 1.5 in. for material 0.125 to 0.5 in. thick, and should be increased for high yield strength materials such as stainless steel.[^R0490]

# Equations

- $D_{\min} = d + 2(k + m)$ — minimum roll diameter; d shaft diameter, k keyway height in roll, m minimum roll material thickness[^R0490]
- $D_{\min} = d + 2k + 0.143d^{1.4}\ (\text{imperial})$ — empirical minimum roll diameter with shaft diameter d and keyway height k in inches[^R0490]
- $D_{\min} = d + 2k + 0.265d^{1.07}\ (\text{metric})$ — empirical minimum roll diameter in millimetres[^R0490]

# Related concepts

- [roll diameter increment](/tooling_equipment/roll-diameter-increment.md)
- [maximum roll diameter](/tooling_equipment/maximum-roll-diameter.md)

[^R0490]: Roll Forming Handbook (2005), p. 97, 98
