---
type: Operation
title: V-bending
description: V-bending is a simple sheet bending operation in which a V-shaped punch forces sheet into a V-shaped die groove to a set angle, with springback observed after unloading.
tags:
- v bending
- springback
- bending
- press brake
- sheet metal forming
- tooling
aliases:
- v bending
- v-bending
sources:
- id: R0363
  resource: /references/R0363.md
  title: 'High Voltage, High Hopes: A Cautionary Tale of Through-Thickness Electroplastic for Springback Reduction'
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
V-bending is a simple sheet forming operation in which a V-shaped punch presses sheet into a V-shaped die groove to produce acute, obtuse or 90° bends [^R0403][^R0550]. It is the most common bending method and is performed on a press brake [^R0403]. The bend is formed by moment from the punch, without blank holding or applied tension [^R0412]. Springback after unloading is used as an indicator of tool performance [^R0550].

# Key facts

### Setup and mechanics
- In the demonstrated V-bending setup there is no blank holding and no applied tension, so the sheet is bent only by moment from the punch; no lubricant was used [^R0412].
- The experimental V-bend used a 90° bend angle, a 10 mm punch radius and a 10.8 mm die radius to accommodate the sheet thickness [^R0363].
- Specimens of 50 mm × 100 mm were placed with the rolling direction parallel to the bend axis [^R0363].
- The punch corner radius can be changed to study its effect on deformation and springback [^R0412].

### Springback
- After the punch is withdrawn the sheet relaxes (springback), so the included angle increases relative to the die angle; comparing the included angle with the die angle gives a measure of springback [^R0412].
- Spring-back angle and the resulting bend radius are used as indicators of tool performance in V-bending [^R0550].
- The V-shape of the punch is typically designed to compensate spring-back so that the bend radius and angle fall within part tolerance [^R0550].

### Tooling and process
- Polymer tools in V-bending changed surface topography until steady state near five strokes [^R0550][^R0550].

### Application and factors
- V-bending is ideal for low production volumes [^R0403].
- The bending factor for V-bending is 1.33 [^R0403].

# Equations
- Bending factor for V-bending: $K = 1.33$, the value given for this operation [^R0403].

# Practical guidance
- Design the V-shape of the punch to compensate springback so that bend radius and angle fall within part tolerance [^R0550].
- Use springback angle and bend radius as indicators when assessing tool performance [^R0550].
- Compare the included angle with the die angle to quantify springback [^R0412].

# Related concepts

- [springback](/springback_residual/springback.md)
- [electro-plastic effect](/rate_temperature/electro-plastic-effect.md)
- [bending](/plasticity/bending.md)
- [press brake](/tooling_equipment/press-brake.md)
- [bending force](/tooling_equipment/bending-force.md)
- [spring-back](/springback_residual/spring-back.md)
- [polymer tool](/tooling_equipment/polymer-tool.md)

[^R0363]: High Voltage, High Hopes: A Cautionary Tale of Through-Thickness Electroplastic for Springback Reduction (2025), p. 8, 9
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 219, 223
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 297, 298
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 70, 86, 94
