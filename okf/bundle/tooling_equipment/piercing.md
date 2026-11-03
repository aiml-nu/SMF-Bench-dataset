---
type: Process
title: piercing
description: Piercing is a shearing operation that punches holes or internal shapes in sheet, where the punchout is scrap and the remaining strip is the workpiece.
tags:
- piercing
- shearing
- punch and die
- hole making
- clearance
- sheet metal
sources:
- id: R0150
  resource: /references/R0150.md
  title: Metal stamping (Lecture 2)
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0482
  resource: /references/R0482.md
  title: Mechanical servo press technology for metal forming
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0493
  resource: /references/R0493.md
  title: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Piercing is a shearing operation that punches holes or internal shapes in sheet metal. It uses essentially the same closed-outline shearing action as blanking, but the cut-out is scrap and the remaining strip is the workpiece. The punch is sized to the hole diameter while the die is enlarged by twice the clearance. [^R0152][^R0403]

# Key facts

### Process and tooling
- Piercing is basically the same shearing action as blanking, but the cut-out part is scrap. [^R0403]
- In piercing the punchout is scrap and the remaining strip is the workpiece. [^R0152]
- Piercing die diameter is the hole diameter plus twice the clearance, while the piercing punch diameter equals the hole diameter. [^R0403]
- Piercing creates a hole and forms the surrounding material out of its original plane without generating a slug or cutout. [^R0490]
- Piercing does not generate a slug; the metal is pushed back, forming a jagged flange on the back side of the hole. [^R0493]

### Design limits
- Pierced hole diameters should not be less than the metal thickness. [^R0152][^R0150]
- Minimum distance between holes, or from a hole to the stock edge, should be at least equal to the metal thickness. [^R0152]
- Hole spacing should be at least twice the stock thickness, preferably three times the hole diameter for die strength. [^R0150]
- Holes too close to an edge cause the adjacent edge to bulge; the minimum edge distance is one stock thickness, preferably 1.5 to 2 times that. [^R0150]
- Width of any projection or slot should be at least one times the metal thickness. [^R0152]

### Long billets
- When a long billet is pierced, the slug volume is significant and the pierced surface quality is poor. [^R0482]
- Piercing magnesium alloy at room temperature with counter pressure from a servo press produced a long smooth shear surface. [^R0482]

# Equations
- Minimum hole diameter: $d_{min}\geq t$, where $d$ is hole diameter and $t$ is stock thickness. [^R0150]
- Minimum hole spacing: $s_{min}=2t$, where $s$ is hole spacing and $t$ is stock thickness. [^R0150]
- Die and punch sizing: $D_{die}=D_h+2c$ and $D_{punch}=D_h$, where $D_h$ is hole diameter (mm) and $c$ is clearance (mm). [^R0403]

# Practical guidance
- Keep hole diameters at or above the stock thickness, and keep hole-to-hole and hole-to-edge distances at least one stock thickness, preferably 1.5 to 2 times that for edges and about three times the hole diameter between holes for die strength. [^R0152][^R0150]
- When piercing long billets, apply counter pressure to improve the pierced surface quality. [^R0482]

# Related concepts

- [blanking](/tooling_equipment/blanking.md)
- [punching](/tooling_equipment/punching.md)
- [sheet thickness](/quality_defects/sheet-thickness.md)
- [burr](/quality_defects/burr.md)
- [shearing](/tooling_equipment/shearing.md)
- [clearance](/tooling_equipment/clearance.md)
- [shearing force](/tooling_equipment/shearing-force.md)
- [counter pressure](/tooling_equipment/counter-pressure.md)
- [partial punching](/tooling_equipment/partial-punching.md)

[^R0150]: Metal stamping (Lecture 2) (), p. 3, 4
[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 9, 17
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 203
[^R0482]: Mechanical servo press technology for metal forming (2011), p. 16, 17
[^R0490]: Roll Forming Handbook (2005), p. 5
[^R0493]: Mod-1 Lec-7 Sheet Metal Operations (Manufacturing Processes I) (2009), p. 10
