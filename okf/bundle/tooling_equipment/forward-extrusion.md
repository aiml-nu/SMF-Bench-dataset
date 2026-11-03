---
type: Process
title: forward extrusion
description: Forward extrusion is a direct extrusion process in which the billet is pushed by the ram through a die so that metal flows in the ram direction, and it is the most common extrusion method.
tags:
- extrusion
- forward extrusion
- metal forming
- die forming
- pinion gears
- temperature effects
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0482
  resource: /references/R0482.md
  title: Mechanical servo press technology for metal forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Forward extrusion is direct extrusion in which the ram pushes the billet through a die, so the metal flows in the same direction as the punch. It is the most common extrusion method. It is used for forming pinion gears and splines, and it is sensitive to temperature rise along the stroke.

# Key facts
### Surface quality and force
- Forward extrusion gives better surface quality than backward extrusion because the billet's inferior cast skin is pushed through the die.[^R0317]
- Forward extrusion requires a higher extrusion force because the billet must be pressed through the container, and its peripheral layers are strongly predeformed by sliding along the container wall.[^R0317]

### Temperature and dimensional accuracy
- In forward extrusion of pinion gears, the deforming-zone temperature changes progressively during the stroke, causing tooth dimensional error to vary along the axis.[^R0482]
- Varying the extrusion speed on a servo press kept the tooth dimensional error to a minimum along the full length.[^R0482]

### Process variants
- Forward extrusion with a moving container or a counter punch can lower filling pressure and improve tooth uniformity in gear and spline forming.[^R0482]

# Practical guidance
- Vary the extrusion speed on a servo press to keep tooth dimensional error to a minimum along the full length of pinion gears.[^R0482]
- Consider a moving container or a counter punch to lower filling pressure and improve tooth uniformity in gear and spline forming.[^R0482]

# Related concepts

- [backward extrusion](/process_design_simulation/indirect-extrusion.md)
- [slide motion profile](/tooling_equipment/slide-motion-profile.md)
- [dimensional accuracy](/quality_defects/dimensional-accuracy.md)
- [counter pressure](/tooling_equipment/counter-pressure.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 36
[^R0482]: Mechanical servo press technology for metal forming (2011), p. 15, 16, 17
