---
type: Property
title: surface quality
description: The finish of a formed sheet metal panel, judged by light reflection and hand feel, with waves and marks as the main anomalies.
tags:
- surface quality
- sheet metal
- inspection
- waviness
- wheeling
- incremental forming
sources:
- id: R0191
  resource: /references/R0191.md
  title: English Wheel for beginners
- id: R0215
  resource: /references/R0215.md
  title: 'Metal Shaping for Beginners: English Wheel Basics (Part 2)'
- id: R0269
  resource: /references/R0269.md
  title: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Surface quality is the finish of a formed sheet metal panel, judged mainly by how light reflects from it and by hand feel. Waviness and stop marks are the main anomalies to correct. In incremental forming, the finish depends strongly on feed values and temperature. [^R0191][^R0215][^R0269]

# Key facts

### Inspection
- Waviness is found by holding a reflective check tool up to the panel and looking for weak and strong areas in the reflected flow. [^R0191]
- Surface anomalies are seen by holding the panel against a white or light surface; high spots appear as strongs and low spots as weeks. The weeks must be brought up to the strongs for a smooth flow. [^R0215]
- Working without gloves lets the operator feel surface defects by hand while also inspecting in light. [^R0215]

### Causes and correction
- Weak areas are pumped up with light passes. [^R0191]
- Final cross wheeling at low pressure blends the surface. However, it can slightly change the arrangement value, so the fit must be rechecked. [^R0191]
- Dirt, oil, and marker ink on the wheel surfaces print into the panel. [^R0191]
- Foreign material or build-up on the top wheel prints onto the panel. [^R0215]

### Incremental forming
- Surface quality in incremental forming depends on feed values and temperature, which becomes a key constraint in process planning. [^R0269]

# Practical guidance
- Keep wheel surfaces clean. [^R0191][^R0215]
- Clean wheels with fine abrasive (600 grit) and polish them frequently. [^R0215]
- Final cross wheeling at low pressure blends the surface, then recheck the arrangement value. [^R0191]

# Related concepts

- [english wheel](/tooling_equipment/english-wheel.md)
- [arrangement value](/plasticity/arrangement-value.md)
- [wheel cleanliness](/quality_defects/wheel-cleanliness.md)
- [stop mark](/quality_defects/stop-mark.md)
- [pressure zone](/tooling_equipment/pressure-zone.md)
- [trajectory planning for incremental forming](/process_design_simulation/trajectory-planning-for-incremental-forming.md)

[^R0191]: English Wheel for beginners (), p. 1, 2, 16, 17
[^R0215]: Metal Shaping for Beginners: English Wheel Basics (Part 2) (), p. 2, 3, 8, 11
[^R0269]: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach (2014), p. 12
