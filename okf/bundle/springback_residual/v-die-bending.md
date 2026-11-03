---
type: Process
title: v-die bending
description: V-die bending forms a sheet over a V-shaped die with a punch, where secondary bent-up regions can cause reverse springback.
tags:
- v die bending
- springback
- sheet metal forming
- bending
- fea
- secondary bend
aliases:
- V-die bending
sources:
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
V-die bending forms a sheet by pressing it between a V-shaped die and a punch until the legs become tangential to the die faces. The initial stage resembles air bending, but the process continues beyond it. Two bent-up regions, primary and secondary, develop and cause springback in opposite directions. [^R0397]

# Key facts

### Bending mechanism
- The initial stage of V-die bending is similar to air bending, but the process continues until the workpiece legs become tangential to the die faces. [^R0397]
- Just before full load, the sheet ends leave the die and rest on the punch; secondary bent-up regions form above the main bend. [^R0397]

### Springback
- Two different bent-up regions (primary and secondary) exist in V-die bending and cause springback in opposite directions. [^R0397]
- The secondary bent-up regions cause springback in the opposite direction to the main region, which can produce reverse (negative) springback. [^R0397]

### Geometry and process range
- In V-die bending the punch-die clearance equals the workpiece thickness. [^R0397]
- Typical workpiece thickness is 0.5 mm to 25 mm. [^R0397]
- Studied FEA cases used bending angles of 85 and 90 degrees, thicknesses of 1.5 to 2.5 mm, punch radii of 2 to 4 mm and workpieces of 140x50 mm. [^R0397]

### Stress
- Maximum tensile stress occurs on the outer surface and maximum compressive stress on the inner surface, beneath the punch. [^R0397]
- Maximum residual von Mises stress in V-die bending is lower than the fully loaded value, with a significant drop after the punch backs off. [^R0397]

# Practical guidance
- Studies on this process have used FEA and ANN to analyse its springback behaviour. [^R0397]

# Related concepts

- [springback](/springback_residual/springback.md)
- [punch radius](/tooling_equipment/punch-radius.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [wipe bending](/plasticity/wipe-bending.md)
- [clearance](/tooling_equipment/clearance.md)
- [air bending](/tooling_equipment/air-bending.md)
- [secondary bent-up region](/springback_residual/secondary-bent-up-region.md)

[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 3, 37, 58, 92
