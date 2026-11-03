---
type: Defect
title: pillow effect
description: The pillow effect is a bulging defect at the bottom of incrementally formed sheet parts, driven by tool geometry, step size and lack of sheet support.
tags:
- incremental forming
- pillow effect
- bulging
- tool diameter
- dimensional accuracy
- sheet metal
sources:
- id: R0079
  resource: /references/R0079.md
  title: In-situ springback compensation in incremental sheet forming
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The pillow effect is an upward bulge or deviation in the flat bottom region of an incrementally formed sheet part. It is a dimensional error in which the sheet center bulges because it is unsupported beneath the forming tool. The effect is attributed to compressive plastic deformation at the tool contact rather than elastic springback [^R0405][^R0079].

# Key facts

### Occurrence and cause
- Appears in single-point incremental forming when the sheet is not supported beneath the forming tool [^R0405].
- Hemispherical tools cause a bulge at the bottom of the formed part [^R0405].
- Believed to come from compressive plastic deformation rather than elastic springback [^R0079].
- Still affected the bottom region of a fish fin part even after compensation [^R0079].

### Influence of tool and process parameters
- Influenced by tool diameter; reduced by smaller tool diameter and smaller step sizes [^R0405].
- Also reported as reduced by larger tool diameter, because a larger contact interface produces more uniform compressive stresses [^R0405].
- Flat-end tools reduce the pillow effect more than spherical tips, since they stretch as well as compress the material [^R0405].
- A flat end tool effectively eliminates the pillow effect and also improves formability and needs lower force [^R0405].
- A spherical tool tip produces less pillow effect with good surface finish than a hemispherical tip [^R0405].

# Practical guidance
- Use a flat end tool or a spherical tool tip rather than a hemispherical tool to reduce the bulge [^R0405].
- Reduce step size to limit the effect [^R0405].
- Note that the notes disagree on tool diameter: one source says smaller tool diameter reduces the effect, while another says larger tool diameter reduces it [^R0405].

# Related concepts

- [springback](/springback_residual/springback.md)
- [tool diameter](/tooling_equipment/tool-diameter.md)
- [dimensional accuracy](/quality_defects/dimensional-accuracy.md)
- [springback compensation](/springback_residual/springback-compensation.md)
- [geometric accuracy](/quality_defects/geometric-accuracy.md)
- [flat end tool](/tooling_equipment/flat-end-tool.md)
- [hemispherical tool](/tooling_equipment/hemispherical-tool.md)
- [forming force](/process_design_simulation/forming-force.md)
- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [two point incremental forming](/process_design_simulation/two-point-incremental-forming.md)

[^R0079]: In-situ springback compensation in incremental sheet forming (2019), p. 4
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 40, 45, 62, 71, 280
