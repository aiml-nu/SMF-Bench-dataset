---
type: Equipment
title: blank holder
description: A blank holder is the clamping element that holds the sheet edge during forming, restraining material flow to control drawing tension, wrinkling and springback.
tags:
- blank holder
- sheet metal forming
- drawing tension
- wrinkling
- springback
- incremental forming
sources:
- id: R0269
  resource: /references/R0269.md
  title: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
- id: R0540
  resource: /references/R0540.md
  title: Yield improvement opportunities for manufacturing automotive sheet metal components
- id: R0541
  resource: /references/R0541.md
  title: 'The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes'
- id: R0542
  resource: /references/R0542.md
  title: An Environmental and Cost Analysis of Stamping Sheet Metal Parts
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A blank holder is a clamp or ring that holds the edges of the sheet during forming. It restrains sheet flow, which increases drawing tension and helps prevent wrinkling and springback. Its design varies between processes, and it can be stationary or move with the tool depending on the variant.

# Key facts

### Function
- The blank holder restrains the part to increase drawing tension; its geometry is limited to simple curvatures.[^R0540]
- It restrains sheet flow to prevent wrinkling and helps minimize springback as the blank is drawn into the female die cavity.[^R0541][^R0542]
- In fluid cell forming, a raised die perimeter acting as a blank holder suppresses wrinkling and springback.[^R0541]
- Contact between the female die and the ring produces a rapid rise in press power as the draw cushion compresses.[^R0542]

### Size and material utilisation
- Complex geometries require larger blank holder and addendum surfaces to be formed without failure, which increases yield losses.[^R0540]
- The blank holder area adds to the blank size and stamping scrap.[^R0540]
- Reducing the blank holder and addendum area is an effective strategy for improving material utilisation, but it needs further research because it can raise failure risk.[^R0540]

### Incremental forming variants
- In two point incremental forming the blank holder may move downwards with the forming tool, or the die may move upwards while the tool presses the sheet.[^R0269]
- In the two-sided die-less system the sheet is fixed at its sides by blank holders mounted on support rods on a base plate.[^R0269]
- For SPIF, a rigid blankholder plate on four posts clamps the sheet; faceplates are used to achieve high accuracy and avoid undesired draw-in.[^R0492]
- In TPIF a vertically moveable blankholder is essential.[^R0492]

# Practical guidance
- For SPIF, use a rigid blankholder plate with faceplates to achieve high accuracy and avoid undesired draw-in.[^R0492]
- For TPIF, use a vertically moveable blankholder.[^R0492]
- Reducing blank holder and addendum area can improve material utilisation, but the associated failure risk requires further study.[^R0540]

# Related concepts

- [two point incremental forming](/process_design_simulation/two-point-incremental-forming.md)
- [addendum surface](/process_design_simulation/addendum-surface.md)
- [draw bead](/tooling_equipment/draw-bead.md)
- [stamping](/tooling_equipment/stamping.md)
- [springback](/springback_residual/springback.md)
- [two-sided incremental sheet forming](/process_design_simulation/two-sided-incremental-sheet-forming.md)
- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [yield loss](/economics_sustainability/yield-loss.md)
- [drawing](/process_design_simulation/drawing.md)
- [fluid cell forming](/tooling_equipment/fluid-cell-forming.md)
- [wrinkling](/quality_defects/wrinkling.md)

[^R0269]: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach (2014), p. 1, 9
[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 5, 6
[^R0540]: Yield improvement opportunities for manufacturing automotive sheet metal components (2017), p. 18, 23, 49, 55
[^R0541]: The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes (2017), p. 2
[^R0542]: An Environmental and Cost Analysis of Stamping Sheet Metal Parts (2017), p. 1, 3
