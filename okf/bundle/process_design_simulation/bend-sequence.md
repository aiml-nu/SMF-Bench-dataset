---
type: Practice
title: bend sequence
description: The order in which bends of a multi-bend sheet metal part are formed, chosen so that every bend is feasible and machine collisions are avoided.
tags:
- bending
- bend sequence
- sheet metal
- collision avoidance
- process planning
- bend order
sources:
- id: R0248
  resource: /references/R0248.md
  title: 'Ultimate Guide to Metal Bending Tools: DIY and Commercial Options'
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Bend sequence is the order in which the bends of a complex sheet metal part are formed. It is chosen so that every bend is feasible and machine collisions are avoided. One approach determines it through base plane identification, bend categorisation, grouping and prioritisation. Offline simulation can check the full sequence for interference.

# Key facts

### Base plane selection
- The base plane is the largest plane surrounded by the most bends, chosen by scoring area and number of surrounding planes (200 marks total). [^R0402]

### Grouping
- Bends whose axes are coplanar and in the same direction are grouped together; bends equally far from the base plane in the same direction are also grouped. [^R0402]

### Prioritisation
- Bends farther from the base plane are addressed earlier (weight 0.6). [^R0402]
- Bends with more bends in a group are addressed later (weight 0.4). [^R0402]
- Bends above 90 degrees are formed in two stages (weight 0.3). [^R0402]

### Collision and interference reduction
- Bending from the middle outward, bending the shortest flange first, and leaving the most obstructive bends last reduce collisions and interference. [^R0248]
- Offline programming software can simulate the full bend sequence and flag interference points. [^R0248]

# Equations
None given in the notes.

# Practical guidance
- Bend from the middle outward, bend the shortest flange first, and leave the most obstructive bends last to reduce collisions and interference. [^R0248]
- Simulate the full bend sequence in offline programming software to flag interference points. [^R0248]

# Related concepts

- [press brake](/tooling_equipment/press-brake.md)
- [bending die](/tooling_equipment/bending-die.md)

[^R0248]: Ultimate Guide to Metal Bending Tools: DIY and Commercial Options (), p. 22
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 255, 256, 257
