---
type: Process
title: rubber-tool forming
description: Rubber tool forming is a sheet forming set-up in which a rubber-wrapped punch pushes the sheet lying on a rubber workbench, protecting surfaces from damage.
tags:
- rubber tool forming
- sheet metal forming
- rubber workbench
- class A surfaces
- plane strain
- friction
sources:
- id: R0266
  resource: /references/R0266.md
  title: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning
- id: R0274
  resource: /references/R0274.md
  title: Tool path planning of consecutive free-form sheet metal stamping with deep learning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Rubber tool forming is a forming process in which a rubber-wrapped rigid punch deforms the sheet while it lies on a rubber workbench. The sheet contacts only rubber during forming, which allows consecutive local deformation without surface damage. The set-up is suited to Class A surface parts.

# Key facts

### Surface protection
- The workpiece contacts only rubber during forming, so it is protected from scratches and dents, which suits Class A surface parts [^R0274]
- The rubber-tool set-up allows consecutive local deformation without surface damage [^R0274]

### Studied set-up
- In the studied rubber-tool set-up a rubber-wrapped punch of 5 mm radius deforms a 1 mm thick AA6082 sheet of 50 mm length on a natural rubber workbench [^R0266]
- A 30 mm deformation zone and a 10 mm trim zone are used [^R0266]
- The trim zone is left undeformed because high edge shear force can penetrate the workbench rubber and cause FE non-convergence [^R0266]

### Finite element modelling
- In the 2-D study the punch translates only in the Y direction, the workbench rubber is rigid-supported at its base and its midpoint is fixed in all directions [^R0274]
- The friction coefficient between workpiece and rubber was set to 0.76 in the plane strain FE model [^R0274]

# Practical guidance
- Leave the trim zone undeformed, since high edge shear force can penetrate the workbench rubber and cause FE non-convergence [^R0266]

# Related concepts

- [free-form sheet metal stamping](/process_design_simulation/free-form-sheet-metal-stamping.md)
- [springback](/springback_residual/springback.md)
- [curvature](/springback_residual/curvature.md)
- [consecutive free-form stamping](/tooling_equipment/consecutive-free-form-stamping.md)
- [friction](/tribology/friction.md)
- [surface quality](/quality_defects/surface-quality.md)

[^R0266]: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning (2024), p. 3, 4, 5
[^R0274]: Tool path planning of consecutive free-form sheet metal stamping with deep learning (), p. 6, 7, 8
