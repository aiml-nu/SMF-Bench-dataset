---
type: Practice
title: minimum flange length
description: The minimum leg or flange length needed for a bend to form properly without inaccuracy or warping.
tags:
- flange length
- bending
- minimum length
- lips
- z-bend
- air bending
sources:
- id: R0180
  resource: /references/R0180.md
  title: 'Design Tips for Sheet Metal Bending: Best Techniques and Practices'
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Minimum flange or leg length is the shortest bent segment that can be formed properly without inaccurate angles or warping. Legs and lips shorter than this limit are hard to form. Designers are advised to avoid short lips. Limits depend on thickness, bend type and tooling.

# Key facts
- Short legs relative to material thickness may not form properly and can cause inaccurate angles and warping [^R0180]
- In Z-bends, both legs must meet the minimum length to avoid tool collisions [^R0180]
- For 1.0 mm steel or aluminum, minimum leg length for a 90° bend is about 6 mm, rising to about 43 mm at 8.0 mm thickness; these values apply to air bending with standard V-dies [^R0180]
- Lips shorter than four to six times material thickness are not advisable [^R0491]
- Smaller lips of about two times thickness are possible but difficult to form [^R0491]
- Short lips between punched holes and bend lines may not bend to the same degree as longer segments [^R0491]

# Equations
None given in the notes.

# Practical guidance
- Avoid lips shorter than four to six times material thickness [^R0491]
- Make sure both legs of a Z-bend meet the minimum length to avoid tool collisions [^R0180]
- Use the about 6 mm (1.0 mm thickness) to about 43 mm (8.0 mm thickness) range as a reference for 90° air bends with standard V-dies on steel or aluminum [^R0180]

# Related concepts

- [air bending](/tooling_equipment/air-bending.md)
- [bottom bending](/plasticity/bottoming.md)
- [z-bend](/process_design_simulation/z-bend.md)
- [bending force](/tooling_equipment/bending-force.md)
- [bend line](/tooling_equipment/bend-line.md)

[^R0180]: Design Tips for Sheet Metal Bending: Best Techniques and Practices (), p. 14, 15, 16
[^R0491]: Roll Forming Handbook (2005), p. 66, 72
