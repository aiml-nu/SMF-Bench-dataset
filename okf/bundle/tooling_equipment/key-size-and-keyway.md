---
type: Property
title: key size and keyway
description: Keys transmit torque from shafts to rolls; key width is sized from shaft diameter, largest roll diameter and metal thickness, and keyways in rolls are cut with clearance b.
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

Keys transmit torque from shafts to rolls; key width is sized from shaft diameter, largest roll diameter and metal thickness, and keyways in rolls are cut with clearance b.

# Key facts

- Key size is a function of transmitted torque, and shaft diameters are designed for deflection; calculated key width is usually rounded up to the next standard key size.[^R0490]
- For large diameter rolls (10 to 20 in., 250 to 500 mm), key sizes must be increased and keyways should be only slightly wider than the key, b = 0.005 to 0.010 in. (0.13 to 0.25 mm), because the roll inertia damages small keyways when mills are frequently stopped and started.[^R0490]
- Keyway width in rolls equals key width plus b, and keyway depth in rolls equals half the key height plus b, or 2b; all rolls and spacers except shoulder alignment spacers should have matching keyways.[^R0490]
- Key width b clearance for 3/16 to 1/2 in. keys is 1/16 in. (1.5 mm), and for keys over 0.5 in. (12.5 mm) it is 1/8 in. (3 mm).[^R0490]

# Equations

- $W_{\text{inch}} = 0.11 d^{0.65} + 0.002 (D_{\max}^{1.43}) + t^{0.51}$ — Key width in inches, with d shaft diameter (in), D_max largest roll diameter (in), t metal thickness (in); round up to next standard key size.[^R0490]
- $W_{\text{mm}} = 0.34 d^{0.65} + 0.000506 (D_{\max}^{1.43}) + 4.8 t^{0.51}$ — Key width in millimetres, same symbols in mm.[^R0490]

# Related concepts

- [roll diameter](/tooling_equipment/roll-diameter.md)
- [top shaft drive](/tooling_equipment/top-shaft-drive.md)

[^R0490]: Roll Forming Handbook (2005), p. 87, 88
