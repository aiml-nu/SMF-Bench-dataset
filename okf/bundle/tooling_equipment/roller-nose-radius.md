---
type: Property
title: roller nose radius
description: Blending radius of the spinning roller tip, a geometric parameter that affects thickness uniformity, surface quality, forces and contact area.
tags:
- roller geometry
- spinning
- nose radius
- thickness uniformity
- surface quality
- contact area
sources:
- id: R0076
  resource: /references/R0076.md
  title: Analytical solution of the tooling/workpiece contact interface shape during a flow forming operation
- id: R0411
  resource: /references/R0411.md
  title: A review of the mechanics of metal spinning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The roller nose radius is the blending radius on the outer surface of the spinning roller tip. It is a geometric parameter of the roller that influences thickness distribution, surface quality and process forces. Analytical models have assumed it is much larger than the sheet thickness.

# Key facts

### Thickness and surface quality
- In conventional spinning, a large roller nose radius gives uniform thickness distribution and low surface roughness [^R0411]
- A large roller nose radius leads to uniform thickness, low surface roughness and better roundness tolerance [^R0411]
- Dröge reported that thickness drops with increased roller nose radius [^R0411]

### Forces and shear spinning
- In shear spinning, roller diameter and roller nose radius significantly affect the tangential force component [^R0411]
- In shear spinning, a large nose radius gives better surface quality [^R0411]
- Increasing roller nose radius increases the extrusion/drawing component and decreases the rolling component Ayz [^R0076]

### Contact area
- Increasing roller nose radius increases the overall contact area [^R0076]
- Roller nose radius caused the least change in contact area, less than 7 percent over the tested range [^R0076]

### Model limitations
- Hayama's 1977 shear spinning force model assumes the roller nose radius is much larger than the sheet thickness, which is a limitation [^R0411]

### Process window
- The spinning ratio can be raised by increasing roller nose radius to avoid wrinkling [^R0411]

# Practical guidance
- Use a large roller nose radius to obtain uniform thickness, low surface roughness and better roundness tolerance [^R0411]
- Increase roller nose radius to raise the spinning ratio and avoid wrinkling [^R0411]

# Related concepts

- [roller contact area](/process_design_simulation/roller-contact-area.md)
- [attack angle](/process_design_simulation/attack-angle.md)
- [metal spinning](/process_design_simulation/metal-spinning.md)
- [shear spinning](/plasticity/shear-spinning.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [tangential force](/process_design_simulation/tangential-force.md)
- [surface roughness in spinning](/quality_defects/surface-roughness-in-spinning.md)
- [wall thickness distribution](/quality_defects/wall-thickness-distribution.md)
- [flange wrinkling](/quality_defects/flange-wrinkling.md)

[^R0076]: Analytical solution of the tooling/workpiece contact interface shape during a flow forming operation (2010), p. 9, 10
[^R0411]: A review of the mechanics of metal spinning (2010), p. 13, 15, 16, 18, 19
