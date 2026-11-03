---
type: Phenomenon
title: draw-in
description: Draw-in is the inward flow of blank flange material into the die cavity during stamping or forming.
tags:
- draw-in
- deep drawing
- forming limit
- blank holder
- skid lines
- stretching
sources:
- id: R0148
  resource: /references/R0148.md
  title: Lightweight Metal Stamping Optimization Enabled by Artificial Intelligence (ORNL/SPR-2024/3746)
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0518
  resource: /references/R0518.md
  title: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Draw-in is the inward movement of blank flange material into the die cavity during stamping, deep drawing, or combined stretching. It is monitored at specific locations around the blank edge and is used as a proxy for part quality. Its presence changes the forming behaviour, including the forming limit.

# Key facts

### Measurement and quality role
- Draw-in is material inflow at a specific location during stamping; eight locations around the blank edge were monitored on the kidney die [^R0148].
- Draw-in is a reasonable proxy for part quality, but using it as the sole optimization target may not remove splitting [^R0148].

### Effect on forming limit
- The forming limit is remarkably increased by the presence of draw-in, which is a component of deep drawability [^R0455][^R0456].
- Draw-in increases the forming limit remarkably and changes the relation between limiting stretching depth and n value [^R0456].
- Draw-in is a component of deep drawability and is the cause of the weakened n-value relation under combined stretching [^R0456].

### Pure versus combined stretching
- Pure stretching is obtained by locking beads that prevent flange draw-in, whereas combined stretching includes draw-in [^R0455].

### Defects and blank holder effects
- Unbalanced draw-in of the part flange causes skid lines [^R0518].
- A higher blank holder force prevents draw-in and raises punch force [^R0518].

# Practical guidance
- Do not use draw-in as the sole optimization target, since it may not remove splitting [^R0148].
- Balance draw-in around the flange to avoid skid lines [^R0518].
- Increasing blank holder force restricts draw-in but raises punch force [^R0518].

# Related concepts

- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [punch stretchability](/formability_failure/punch-stretchability.md)
- [draw bead](/tooling_equipment/draw-bead.md)
- [draw bead force](/tooling_equipment/draw-bead-force.md)
- [splitting](/formability_failure/splitting.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [skid line](/quality_defects/skid-line.md)

[^R0148]: Lightweight Metal Stamping Optimization Enabled by Artificial Intelligence (ORNL/SPR-2024/3746) (2025), p. 5, 9
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 32, 33, 35
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 32, 33
[^R0518]: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation (2021), p. 2, 4
