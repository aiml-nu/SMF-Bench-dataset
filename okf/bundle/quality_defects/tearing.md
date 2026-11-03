---
type: Defect
title: tearing
description: Tearing is fracture of a formed sheet, usually in the wall or punch-contact region, caused by excessive tensile stress or strain from high blank holder force, excessive friction, excessive drawing, or small radii.
tags:
- tearing
- deep drawing
- fracture
- blank holder force
- forming limit
- sheet metal
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0359
  resource: /references/R0359.md
  title: 'Optimizing Formability in the Production of 304 Stainless Steel Parts: A Comprehensive Study Using SIMULIA ABAQUS and Taguchi Method'
- id: R0379
  resource: /references/R0379.md
  title: An Analysis of Draw-Wall Wrinkling in a Stamping Die Design
- id: R0383
  resource: /references/R0383.md
  title: Effect of Various Parameters on the Wrinkling In Deep Drawing Cylindrical Cups
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0562
  resource: /references/R0562.md
  title: 5 Load instability and tearing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tearing is fracture of the sheet, typically in the wall or punch-contact region, during forming. It occurs when local strains exceed the forming limit or tensile stress in the wall exceeds the load-carrying capacity of the sheet. Together with wrinkling, it bounds the deep drawing process window [^R0383][^R0572][^R0359].

# Key facts

### Causes
- Excessive tensile stress from high blank holder force leads to tearing [^R0379].
- Excessive blank holding force or excessive friction can cause cracks and material breakage [^R0383][^R0389].
- Tearing occurs when blank holder force is too high, restricting material flow into the die [^R0151][^R0403].
- Excess blank holder force restricts metal flow and leads to stretching and tearing [^R0403].
- Excessive drawing ratio or excessive drawing is a cause of tearing [^R0152][^R0359].
- Small punch edge and corner radii were the major reasons for wall breakage (split) [^R0379].
- The most likely local instability in sheet forming is sudden growth of a local neck leading to tearing [^R0562].
- Tearing is likely when forming conditions and geometric parameters are poorly chosen [^R0359].

### Role and consequences
- Tearing and rupture, together with wrinkling, define the process limits of deep drawing [^R0383].
- Tearing is a typical limit to drawing operations; most forming failures are due to thinning or fracture [^R0152].
- Product requirements specify that the stamped part must be free from wrinkles, tears and warping [^R0359].
- Tearing is predicted when strains exceed the forming limit [^R0359].

# Practical guidance
- Increasing small punch edge and corner radii avoided the split; this was validated on a production part [^R0379].
- Limit blank holder force and friction to avoid cracking and material breakage [^R0383][^R0389].

# Related concepts

- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [die corner radius](/tooling_equipment/die-corner-radius.md)
- [punch radius](/tooling_equipment/punch-radius.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [drawing ratio](/process_design_simulation/drawing-ratio.md)
- [local necking](/formability_failure/local-necking.md)
- [ductile fracture](/formability_failure/ductile-fracture.md)
- [limiting drawing ratio](/formability_failure/limiting-drawing-ratio.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 11
[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 36, 43
[^R0359]: Optimizing Formability in the Production of 304 Stainless Steel Parts: A Comprehensive Study Using SIMULIA ABAQUS and Taguchi Method (2023), p. 2, 6
[^R0379]: An Analysis of Draw-Wall Wrinkling in a Stamping Die Design (2002), p. 1, 5
[^R0383]: Effect of Various Parameters on the Wrinkling In Deep Drawing Cylindrical Cups (2012), p. 1, 2, 6
[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 21, 34
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 250
[^R0562]: 5 Load instability and tearing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2
[^R0572]: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4
