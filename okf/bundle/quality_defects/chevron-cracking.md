---
type: Defect
title: chevron cracking
description: Chevron cracking is an internal arrowhead-shaped centre-burst defect that forms along the axis of drawn wire or bar.
tags:
- wiredrawing
- chevron cracking
- centre burst
- internal defect
- tensile stress
- die angle
aliases:
- chevron crack
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Chevron cracking refers to internal, arrowhead-shaped cracks that form on the axis of wire or bar during drawing, also called center burst cracks. They develop where the core of the material is under high tensile stress. The cracks are predicted by FEM to start from voids near the die exit.

# Key facts

### Conditions of occurrence
- Center burst or chevron cracks are likely when wire is drawn with a small reduction and a large half cone die angle, since damage peaks along the wire centre [^R0317]
- Chevron cracks form in wiredrawing with small reductions and large cone angles, where the maximum principal stress is tensile along the centreline [^R0317]
- The risk is highest with a small reduction and large half cone die angle (high alpha parameter), where the core experiences high tensile stresses in three perpendicular directions [^R0317]

### Initiation and growth
- In FEM simulation with element deletion, a void forms on the wire axis early in drawing but does not propagate until a second void forms, after which it grows into an arrowhead (chevron) crack [^R0317]
- Chevron cracks initiate just behind the die, where the principal stress starts to decrease rapidly [^R0317]

### Consequences
- The crack stops growing and the defect is trapped inside the wire as an internal defect [^R0317]
- The trapped internal defect can cause breakage in later drawing passes [^R0317]

# Equations
None given in the source notes.

# Practical guidance
- Avoid drawing with a small reduction combined with a large half cone die angle, since these conditions favour centre burst and chevron cracks [^R0317]

# Related concepts

- [damage parameter](/formability_failure/damage-parameter.md)
- [wiredrawing](/plasticity/wiredrawing.md)
- [cone angle](/process_design_simulation/cone-angle.md)
- [maximum principal stress](/plasticity/maximum-principal-stress.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 421, 434, 444, 466
