---
type: Phenomenon
title: stress concentration
description: Local increase in stress at holes, notches, abrupt geometry changes or surface damage, which can initiate fatigue cracks.
tags:
- stress concentration
- fatigue
- stress riser
- kt
- finite element
- sheet metal
sources:
- id: R0118
  resource: /references/R0118.md
  title: Plane stress and plane strain (Chapter 4)
- id: R0128
  resource: /references/R0128.md
  title: 'Mechanical Performance: States of Stress (Unit 4)'
- id: R0192
  resource: /references/R0192.md
  title: 'Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe)'
- id: R0257
  resource: /references/R0257.md
  title: Metal shrinker/stretcher (forum thread)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Stress concentration is a local increase in stress around holes, openings, notches, abrupt changes in cross-section and surface damage. Such local peaks can initiate fatigue cracks under cyclic loading. It is quantified by a theoretical stress concentration factor. In finite element analysis it is handled with graded mesh refinement where high stress gradients occur.

# Key facts

### Sources of concentration
- Abrupt changes in cross-sectional area of a structure under cyclic loading produce stress concentrations that may induce fatigue cracking and eventual failure [^R0192]
- A scratch or gouge on a highly stressed metal surface creates a stress concentration at the damage point and could lead to part failure [^R0192]
- Stress concentration occurs at notches, teeth marks or grip features and can start cracks under cyclic loading [^R0192]
- Jaws with teeth on a shrinker/stretcher grip may create local stress risers that could later promote vibration cracking, according to a forum question [^R0257]
- A repair that is too strong can create stress risers that cause cracks in other locations [^R0192]

### Quantification
- Stress concentration is quantified by the theoretical factor Kt, the ratio of maximum stress to nominal stress [^R0128]
- The peak stress at the ends of an elliptical hole increases with the ratio a/b, so a narrow crack normal to the tensile direction gives very high stress concentration [^R0128]

### Mitigation and modelling
- Reinforcing an opening by a thicker skin and a thick edge band reduces stress concentration around the opening [^R0118]
- A graded element mesh is used where high stress gradients are expected, such as around a circular hole [^R0118]

# Equations
- $K_t = \sigma_{max} / \sigma_{nominal}$, where $K_t$ is the theoretical stress concentration factor, $\sigma_{max}$ is the maximum local stress and $\sigma_{nominal}$ is the nominal stress [^R0128]

# Practical guidance
- Repairs should carry required loads without excess strength, because an over-strong repair can create stress risers [^R0192]
- Reinforce openings with a thicker skin and a thick edge band to reduce stress concentration [^R0118]
- Use graded mesh refinement in finite element models where high stress gradients are expected [^R0118]

# Related concepts

- [plane stress](/plasticity/plane-stress.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [cracking](/quality_defects/cracking.md)

[^R0118]: Plane stress and plane strain (Chapter 4) (2000), p. 13, 16
[^R0128]: Mechanical Performance: States of Stress (Unit 4) (), p. 33, 34
[^R0192]: Chapter 4: Aircraft Metal Structural Repair (Aviation Maintenance Technician Handbook - Airframe) (), p. 1, 2
[^R0257]: Metal shrinker/stretcher (forum thread) (2011), p. 12
