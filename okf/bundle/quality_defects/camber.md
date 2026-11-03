---
type: Defect
title: camber
description: Lateral (sideways) curvature of a strip or roll-formed part in the horizontal plane, a straightness defect that arises from edge length differences, roll setup, material, slitting or embossing.
tags:
- camber
- straightness
- roll forming
- defects
- sheet metal
- strip edge
sources:
- id: R0481
  resource: /references/R0481.md
  title: 'Contour Roll Forming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Camber is the deviation of a roll-formed part or strip edge from a straight line in the horizontal plane, measured after forming. It is a straightness defect in which the strip curves sideways, typically because one edge is longer than the other. It may come from the material, slitting, equipment misalignment or uneven embossing.

# Key facts

### Mechanism
- During roll forming the shorter edge (S) is put under tension and the longer convex edge (L) is compressed, and may become wavy [^R0490]
- The concave edge is shorter and is compressed or wavy when straightened in the mill [^R0490]
- Nonparallel rolls produce coils with one edge thicker than the other, and the uneven thickness causes camber [^R0490]

### Causes
- Slitting does not remove camber from the coil; dull slitting knives or excessive force may induce camber in straight material [^R0490]
- Slitting-induced camber, burr, or waviness along one edge of the strip can cause camber [^R0491]
- Misaligned uncoiler, press, roll forming mill, or other line equipment can cause camber [^R0491]
- Uneven embossing depth on the two sides, or a small tilt of the embossing roll, can induce camber [^R0491]
- Curve or sweep can result from incorrect horizontal roll alignment and uneven forming pressure in a pair of rolls [^R0481]

### Diagnosis
- Camber in the material is identified by flipping the coil: if camber stays in the same direction in the finished product, the material is not the cause [^R0491]

### Consequences
- Excessive camber causes holes prepunched in a straight line to appear on a curved scallop pattern and notches to fall off bend lines after forming [^R0490]

### Tolerance
- A roll-formed part's curve (sweep) can be held to within +1 mm/m (1/8 in. in 10 ft) [^R0481]

# Practical guidance
- Automated camber correctors for narrow strip and special levelers for wide strip can eliminate or reduce camber effects [^R0490]
- Use the coil-flip test to decide whether the material or the process is the source of camber [^R0491]
- Keep slitting knives sharp and avoid excessive slitting force to limit slitting-induced camber [^R0490]

# Related concepts

- [bow](/quality_defects/bow.md)
- [waviness](/quality_defects/waviness.md)
- [twist](/springback_residual/twist.md)
- [strip width tolerance](/tooling_equipment/strip-width-tolerance.md)
- [rolling crown](/tooling_equipment/rolling-crown.md)
- [slitting](/tooling_equipment/slitting.md)
- [edge waviness](/quality_defects/edge-waviness.md)
- [straightener](/tooling_equipment/straightener.md)

[^R0481]: Contour Roll Forming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 10
[^R0490]: Roll Forming Handbook (2005), p. 74, 75, 185, 186
[^R0491]: Roll Forming Handbook (2005), p. 130
