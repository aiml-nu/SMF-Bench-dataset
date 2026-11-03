---
type: Process
title: upset forging
description: Upset forging increases a bar's diameter while reducing its length, commonly used to form bolt and nail heads by cold heading.
tags:
- upset forging
- cold heading
- fastener heads
- open-die forging
- closed-die forging
- volume constancy
sources:
- id: R0325
  resource: /references/R0325.md
  title: Metal forming processes (lecture slides)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Upset forging, also called cold heading, increases the diameter of a bar while reducing its length. It is an open-die operation in which the bar is gripped and headed, and it is widely used to form the heads of bolts and nails. In industry the process is also carried out as closed-die forging [^R0403][^R0325].

# Key facts

### Applications
- Upset forging (cold heading) is commonly used to manufacture bolts and nails [^R0403].
- Industry performs upset forging as closed-die forging [^R0325].

### Geometric limits
- The bar projection out of the grip die should not exceed three times the bar diameter [^R0403].
- If the projection-to-diameter ratio is at most 2, a single heading operation is feasible; above 2, two operations are assumed [^R0403].
- The maximum length upset in a single blow is about three times the initial wire diameter [^R0325].

# Equations
- Constant volume in upset heading: $\frac{\pi}{4}D_o^2 h_o = \frac{\pi}{4}D_f^2 h_f$ [^R0403], where $D_o$ is the bar diameter, $h_o$ the projection length, $D_f$ the head diameter and $h_f$ the head thickness.

# Practical guidance
- Keep the bar projection out of the grip die at or below three times the bar diameter [^R0403].
- Use a single heading operation when the projection-to-diameter ratio is at most 2; assume two operations when it is above 2 [^R0403].

# Related concepts

- [closed-die forging](/process_design_simulation/closed-die-forging.md)
- [forging force](/plasticity/forging-force.md)

[^R0325]: Metal forming processes (lecture slides) (), p. 19, 20
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 114, 117, 118
