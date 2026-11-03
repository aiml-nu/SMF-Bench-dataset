---
type: Property
title: reverse bending strain
description: Strain from the reduction in sheet curvature during forming, used with contact pressure as a skid line criterion.
tags: []
sources:
- id: R0514
  resource: /references/R0514.md
  title: Criteria for Predicting Skid Line by Simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Strain from the reduction in sheet curvature during forming, used with contact pressure as a skid line criterion.

# Key facts

- Reverse bending strain is defined as (maximum curvature minus minimum curvature) times sheet thickness divided by 2; it stays zero while curvature keeps increasing and appears only when curvature starts to decrease.[^R0514]
- Reverse bending strain at the skid line location decreased from 0.633 to 0.362 as die fillet increased from 3 mm to 8 mm, following the same trend as surface roughness.[^R0514]
- Simulated reverse bending strain reached 3.81% at 0.6 µm roughness and 5.19% at 0.9 µm roughness for AL6061-T6.[^R0514]

# Equations

- $\varepsilon_{rb}=\frac{(\kappa_{max}-\kappa_{min})\,t}{2}$ — Reverse bending strain: difference between maximum and minimum curvature times sheet thickness t divided by 2.[^R0514]

# Related concepts

- [skid line](/quality_defects/skid-line.md)
- [die fillet](/tooling_equipment/die-fillet.md)
- [drawbead](/tooling_equipment/drawbead.md)
- [surface roughness](/quality_defects/surface-roughness.md)

[^R0514]: Criteria for Predicting Skid Line by Simulation (2017), p. 12, 14, 19, 20
