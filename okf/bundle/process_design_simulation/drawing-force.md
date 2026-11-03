---
type: Property
title: drawing force
description: The force required to pull a wire, strip or blank through a die or over a punch, made up of deformation, friction and shear components.
tags:
- drawing force
- deep drawing
- wire drawing
- die friction
- lubrication
- sheet metal forming
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0466
  resource: /references/R0466.md
  title: Effects of die surface patterning on lubrication in strip drawing
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Drawing force is the force needed to pull material through a die or draw a blank into a punch cavity. In wire drawing it is the sum of homogeneous deformation, die friction and die shear components. It is influenced strongly by friction, so lubrication reduces it [^R0317][^R0317]. In deep drawing, the maximum drawing force can be estimated from punch and blank geometry and the material's ultimate tensile strength [^R0403].

# Key facts

### Components and friction
- The drawing force is the sum of a homogeneous deformation component, a die friction component and a die shear component [^R0317].
- Higher friction raises the drawing force, so lubrication lowers it [^R0317].

### Die surface effects
- In smooth-die tests, drawing force falls after initial yielding and then remains fairly constant [^R0466].
- Grooves parallel to the drawing direction produced a fluctuating and higher drawing force than smooth dies [^R0466].
- Grooves perpendicular to the drawing direction gave a much lower drawing force than smooth dies [^R0466].

### Stroke position
- The drawing force usually reaches its maximum at about one-third of the punch stroke [^R0403].

### Measurement
- Force needed to pull strip through dies has been measured by strain gauges on the shackle, and it rises with friction [^R0317].

# Equations
- Total drawing force: $F = F_{dh} + F_{df} + F_{ds}$, where $F$ is the total drawing force, $F_{dh}$ the homogeneous deformation component, $F_{df}$ the die friction component and $F_{ds}$ the die shear component [^R0317].
- Maximum drawing force in deep drawing: $F = \pi D_p t \sigma_{UTS}\left(\frac{D_b}{D_p} - 0.7\right)$, where $F$ is in N, $D_p$ is punch diameter (mm), $t$ is thickness (mm), $\sigma_{UTS}$ is ultimate tensile strength (MPa) and $D_b$ is blank diameter (mm) [^R0403].

# Practical guidance
- Lubricate the die interface, since lower friction reduces drawing force [^R0317].
- Avoid grooves parallel to the drawing direction if a lower and steadier force is wanted; perpendicular grooves gave a much lower force than smooth dies [^R0466][^R0466].

# Related concepts

- [siebel drawing force equation](/process_design_simulation/siebel-drawing-force-equation.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [strip drawing](/tribology/strip-drawing.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 398, 404, 412
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 252, 253
[^R0466]: Effects of die surface patterning on lubrication in strip drawing (2009), p. 3, 4
