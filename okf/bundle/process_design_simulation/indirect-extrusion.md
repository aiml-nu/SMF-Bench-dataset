---
type: Process
title: backward extrusion
description: Indirect extrusion pushes the billet through a die carried on a hollow ram, so the billet moves with the container and metal flows opposite to ram motion.
tags:
- extrusion
- indirect extrusion
- backward extrusion
- friction
- ram pressure
- container
aliases:
- indirect extrusion
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0482
  resource: /references/R0482.md
  title: Mechanical servo press technology for metal forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Indirect extrusion forces metal through a die mounted on a hollow ram, so the metal flows opposite to the ram motion. Because the billet does not move relative to the container wall, friction is reduced and the shear zone stays small, close to the die. The process needs lower force than direct extrusion, although its use is limited by the hollow-ram exit path. [^R0317][^R0403]

# Key facts

### Force and friction
- Indirect (backward) extrusion needs lower extrusion force and gives better dimensional stability, with nearly uniform deformation along the profile. [^R0317]
- There is no relative motion between billet and container wall, so the shear zone forms only adjacent to the die and contains much less material than in direct extrusion. [^R0317]
- Indirect extrusion reduces friction by 25 to 30 percent, allowing larger billets and smaller ram force and power. [^R0403]
- Indirect extrusion has less tendency for cracking since no frictional heat occurs, and longer container liner life. [^R0403]

### Limitations
- The extrudate must exit through a hollow ram, which is difficult for multihole dies or large circumferences; peripheral billet layers flow more easily through the die. [^R0317]
- Extrusion pressure becomes too high when the extrusion ratio is large. [^R0482]
- The non-steady-state back-end region appears only if the billet is extruded almost completely. [^R0317]

### Flow behaviour
- Material initially in the corner between die and container undergoes very large deformation, and part of it remains in front of the die and forms the heavily deformed outer surface layer of the extruded rod. [^R0317]
- Unlike forward extrusion, backward extrusion does not form a dead-zone ahead of the die in the same way; FEM predicted very different deformation patterns for the two processes. [^R0317]

### Cup part accuracy
- Outer diameter accuracy of backward-extruded cups depends on the deformation speed history, because it sets the final temperature distribution and thus the heat contraction on cooling. [^R0482]
- A high-speed stroke without multiple strikes gave the smallest outer diameter error, because heat contraction balanced elastic springback. [^R0482]

### Experimental and FEM study (AA 6082)
- Laboratory experiment: 100 mm container, flat-faced die with 15.8 mm hole, 95 mm diameter by 250 mm long AA 6082 billet, ram speed 2 mm/s. [^R0317]
- Billet and container initial temperatures were 505 °C and 437 °C, leaving a 19 mm discard at end of extrusion. [^R0317]
- In the FEM model the die hole was enlarged to 28 mm and the die-to-bearing radius to 2 mm to ease simulation; the billet was rigid-plastic with non-isothermal heat generation. [^R0317]
- Simulation used sticking friction over most tooling contact, with Tresca friction (m = 1) only at the die face near the hole and in the bearing channel. [^R0317]

# Equations
- Ram pressure for indirect extrusion with circular die: $p_{i.e} = Y_f\varepsilon_x$ [^R0403]
  - $p_{i.e}$: ram pressure for indirect extrusion
  - $Y_f$: flow stress of the material
  - $\varepsilon_x$: extrusion strain

# Practical guidance
- For cup-shaped backward-extruded parts, use a high-speed stroke without multiple strikes to minimise outer diameter error. [^R0482]

# Related concepts

- [direct extrusion](/process_design_simulation/direct-extrusion.md)
- [forward extrusion](/tooling_equipment/forward-extrusion.md)
- [shear zone in extrusion](/plasticity/shear-zone-in-extrusion.md)
- [emptying diagram](/process_design_simulation/emptying-diagram.md)
- [effective strain](/plasticity/effective-strain.md)
- [sticking friction](/tribology/sticking-friction.md)
- [tresca friction](/tribology/tresca-friction.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [extrusion ratio](/plasticity/extrusion-ratio.md)
- [dimensional accuracy](/quality_defects/dimensional-accuracy.md)
- [springback](/springback_residual/springback.md)
- [slide motion profile](/tooling_equipment/slide-motion-profile.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 36, 205, 206, 369, 370, 375
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 126, 139
[^R0482]: Mechanical servo press technology for metal forming (2011), p. 15
