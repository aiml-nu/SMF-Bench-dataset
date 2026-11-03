---
type: Process
title: discrete die forming
description: Discrete die forming is a sheet metal forming approach that uses a reconfigurable die built from many independently positioned pins or segments, so different shapes can be formed without dedicated rigid tooling.
tags:
- sheet metal forming
- discrete die forming
- reconfigurable tooling
- pin die
- flexible forming
- small-lot production
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0300
  resource: /references/R0300.md
  title: Path-dependent plasticity and 3D discrete forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Discrete die forming is a sheet metal forming approach in which the die surface is built from many small, independently positioned pins or segments. Their heights can be reconfigured to form different shapes without dedicated hard tooling. The approach uses a geometrically reconfigurable die so a range of product shapes can be made without changing tools [^R0300][^R0151].

# Key facts

### Economic motivation
- Eliminating expensive rigid dies makes discrete die forming attractive for small-lot applications where traditional dies remain too expensive [^R0300].
- Reconfiguring the die instead of changing tools saves production time [^R0300].

### Forming modes
- In a rigid-mode sequence with fixed pin positions, stress and strain distributions are comparable to forming with a rigid die [^R0300].
- In an adaptive mode where pin positions change continuously, a different internal stress and strain distribution results for the same outer geometry [^R0300].

### Die construction
- The die surface is defined by an array of individually adjustable die elements, so the shape can be changed by repositioning them [^R0151].

# Equations
No equations are given in the source notes.

# Practical guidance
- Use discrete die forming where small lot sizes make dedicated rigid dies too expensive, since the same die can produce different shapes [^R0300].

# Related concepts

- [shape control](/process_design_simulation/shape-control.md)
- [stretch forming](/plasticity/stretch-forming.md)
- [multi-point forming](/tooling_equipment/multi-point-forming.md)
- [non-proportional strain path](/plasticity/non-proportional-strain-path.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 73
[^R0300]: Path-dependent plasticity and 3D discrete forming (2005), p. 1, 2
