---
type: Model
title: developed width
description: Blank width needed for a roll-formed section, equal to the material length along the neutral axis (bend allowance).
tags: []
sources:
- id: R0481
  resource: /references/R0481.md
  title: 'Contour Roll Forming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Blank width needed for a roll-formed section, equal to the material length along the neutral axis (bend allowance).

# Key facts

- For bends with inside radius up to about twice thickness in low-carbon steel, the neutral axis lies about one-third of the thickness from the inside surface.[^R0481]
- Equations apply to low-carbon steel; less formable materials need larger values.[^R0481]

# Equations

- $w = r \cdot a / 57.3$ — developed width w for bend radius r (mm) through bend angle a (degrees); 57.3 converts degrees to radians[^R0481]
- $r = r_i + 0.4t \quad (r_i < 2t)$ — effective neutral bend radius r from inside radius r_i and thickness t[^R0481]
- $r = r_i + 0.5t \quad (r_i > 2t)$ — effective neutral bend radius for larger inside radii[^R0481]
- $w = (t \cdot p + r_i) \cdot 0.01745 \cdot a$ — empirical developed width, p is bend factor in percent of thickness[^R0481]
- $p = r_A \cdot 0.04 + 0.3 \quad (r_A < 1)$ — bend factor p from ratio r_A = r_i/t[^R0481]
- $p = (r_A - 1.0) \cdot 0.6 + 0.34 \quad (r_A \geq 1)$ — bend factor for ratio r_A at or above one; capped at 0.45[^R0481]

# Related concepts

- [flower design](/process_design_simulation/flower-design.md)
- [contour roll forming](/tooling_equipment/contour-roll-forming.md)

[^R0481]: Contour Roll Forming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 6
