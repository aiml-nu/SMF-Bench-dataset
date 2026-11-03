---
type: Defect
title: skid line
description: A linear surface defect on stamped sheet metal, typically on non-contact faces of automotive outer panels, caused by sheet material moving over small radii, structural edges or die features and producing a small offset visible after painting.
tags:
- sheet metal
- defect
- skid line
- stamping
- surface quality
- automotive
sources:
- id: R0514
  resource: /references/R0514.md
  title: Criteria for Predicting Skid Line by Simulation
- id: R0518
  resource: /references/R0518.md
  title: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A skid line is a linear surface defect on stamped or deep-drawn sheet metal. It forms when sheet material moves relative to small radii, structural edges or die features such as fillets, ridge lines and drawbeads, causing repeated bending and anti-bending. The result is a small plastic offset of the sheet cross-section that is typically visible on non-contact faces, especially after painting.[^R0518][^R0514]

# Key facts

### Causes
- Skid lines are caused by unbalanced draw-in of the part flange and undesired relative movement of the sheet over structural edges or small radii in the central punch area.[^R0518]
- Skid lines form on the non-contact surface as sheet repeatedly bends, moves and anti-bends over die fillets, ridge lines and drawbeads.[^R0514]
- Skid lines can be created or prevented depending on the blank holder (retention) force, which controls material flow.[^R0518]

### Appearance and geometry
- Linear plastic bending deformation with an offset of a few micrometres.[^R0518]
- Unlike a kink, a skid line shows a significant change in sheet thickness and does not have the same curvature on both sides of the sheet.[^R0518]
- Skid lines become visually relevant after painting.[^R0518][^R0514]

### Significance
- Skid lines are often unavoidable and acceptable on interior or structural body parts.[^R0518]
- On visible outer skin panels they usually lead to scrap; once formed they can only be removed by time-consuming, costly tool rework.[^R0518]
- Skid lines are among the most common defects on automotive body panels; they make the designed appearance unachievable and increase die development cycle and cost.[^R0514]

### Assessment and prior practice
- Skid line severity in production is judged visually by inspection experts on a 1 to 10 scale, with grade below 3 accepted; this judgement is subjective.[^R0514]
- Before the study, skid line solutions were largely case-specific trial-and-error corrections, which increase die trials and repairs.[^R0514]
- FE simulations of skid lines have so far only been reliable for unpainted parts.[^R0518]

# Practical guidance
- Adjust blank holder (retention) force, since it can either create or prevent skid lines.[^R0518]

# Related concepts

- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [die fillet](/tooling_equipment/die-fillet.md)
- [drawbead](/tooling_equipment/drawbead.md)
- [reverse bending strain](/formability_failure/reverse-bending-strain.md)
- [contact pressure](/tribology/contact-pressure.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [kink](/quality_defects/kink.md)
- [skid line limit diagram](/formability_failure/skid-line-limit-diagram.md)
- [punch radius](/tooling_equipment/punch-radius.md)
- [unbending strain](/springback_residual/unbending-strain.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [major strain](/plasticity/major-strain.md)

[^R0514]: Criteria for Predicting Skid Line by Simulation (2017), p. 1, 2, 3, 4, 8
[^R0518]: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation (2021), p. 2, 5
