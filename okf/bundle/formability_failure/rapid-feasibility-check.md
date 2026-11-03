---
type: Equation
title: rapid feasibility check
description: Heuristic check comparing the tube expansion in an operation with a theoretical expansion limit based on strain hardening; developed mainly for automotive steel and aluminium.
tags: []
sources:
- id: R0499
  resource: /references/R0499.md
  title: 'A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Heuristic check comparing the tube expansion in an operation with a theoretical expansion limit based on strain hardening; developed mainly for automotive steel and aluminium.

# Key facts

- If the tube expands less than the calculated limit it will most likely form successfully; if it expands more it will most likely fail, though failures may be overcome by geometry changes or stress-relieving heat treatment.[^R0499]
- Axial feeding raises the predicted formability: with a strain hardening coefficient of 0.45 for annealed stainless steel, the expansion limit is about 1.18 with axial feeding versus about 0.568 without.[^R0499]
- The check uses the maximum possible cross-sectional perimeter of the tube.[^R0499]

# Equations

- $CS_{max} = P_{csmax}^2 / (4\pi) \text{ type limit compared with } CS_{exp}$ — Schematic form only: cross-sectional expansion CS_exp is compared with the theoretical maximum CS_max derived from the maximum perimeter P_csmax; n is the strain hardening coefficient.[^R0499]
- $\text{Limit}(n) = e^{n}-1$ — Expansion limit form implied by the text's worked values (e^0.45-1 = 0.568 and e^0.45... with axial feed 1.18), where n is the strain hardening coefficient.[^R0499]

# Related concepts

- [axial feeding](/formability_failure/axial-feeding.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [tube hydroforming](/tooling_equipment/tube-hydroforming.md)
- [limiting drawing ratio](/formability_failure/limiting-drawing-ratio.md)

[^R0499]: A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing (2020), p. 17, 18
