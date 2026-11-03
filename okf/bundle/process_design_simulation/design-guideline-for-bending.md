---
type: Practice
title: design guideline for bending
description: Rules of thumb for bend width, bend length, grain direction and hole placement near bends in sheet metal design.
tags:
- bending
- design guideline
- bend radius
- grain direction
- hole placement
- tolerances
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
This page collects rule-of-thumb design guidelines for sheet metal bends. The guidelines cover minimum bend width and length relative to sheet thickness and bend radius, orientation of bends relative to grain direction, and minimum distance of holes or slots from bend lines. They also note the practical cost of very tight dimensional tolerances.

# Key facts

### Bend geometry
- The bend width should be at least three times the sheet thickness. [^R0402]
- The minimum acceptable bend length should be at least 2.5 times the sum of sheet thickness and bend radius. [^R0402]

### Grain direction
- Bends should be perpendicular to the grain direction, or as close as possible, to avoid fracture. [^R0402]
- Mutually perpendicular bends should be made at 45 degrees to the grain direction. [^R0402]

### Holes and slots near bends
- The distance from a hole or slot edge to the nearest bend edge should be at least 1.5 times the sum of sheet thickness and bend radius. [^R0402]
- Holes on a bend line should be formed after bending. [^R0402]

### Tolerances
- Dimensional tolerances below 0.04 mm are very difficult to maintain and costly. [^R0402]

# Equations
- Minimum bend length: $L_{min} \ge 2.5\,(t + r)$, where $L_{min}$ is the minimum bend length, $t$ is sheet thickness and $r$ is bend radius. [^R0402]
- Minimum hole or slot edge distance to bend: $d_{min} \ge 1.5\,(t + r)$, where $d_{min}$ is the minimum distance from the hole or slot edge to the bend, $t$ is sheet thickness and $r$ is bend radius. [^R0402]

# Practical guidance
- Orient bends perpendicular to grain direction where possible, and use 45 degrees to grain for mutually perpendicular bends. [^R0402]
- Keep bend width at or above three times sheet thickness and bend length at or above 2.5 times (t + r). [^R0402]
- Keep hole and slot edges at least 1.5 times (t + r) from the bend edge, and form holes on a bend line after bending. [^R0402]
- Avoid specifying tolerances below 0.04 mm unless necessary, since they are difficult and costly to hold. [^R0402]

# Related concepts

- [bending](/plasticity/bending.md)
- [manufacturability assessment](/process_design_simulation/manufacturability-assessment.md)
- [grain direction](/formability_failure/grain-direction.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 62
