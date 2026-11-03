---
type: Process
title: two point incremental forming
description: Two point incremental forming (TPIF) is an incremental sheet forming variant in which a full or partial die or counter tool supports the sheet opposite the forming tool.
tags:
- incremental forming
- two point incremental forming
- TPIF
- sheet metal
- die support
- formability
aliases:
- two-point incremental forming
- two-point incremental sheet forming
sources:
- id: R0269
  resource: /references/R0269.md
  title: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
- id: R0494
  resource: /references/R0494.md
  title: 'The technology of Incremental Sheet Forming: A brief review of the history'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Two point incremental forming (TPIF) is an incremental sheet forming variant in which a forming tool and a supporting tool, either a partial die, a full die or a contour counter tool, act on opposite sides of the sheet. The support is a die or counter tool shaped to the component, so the process is not truly dieless although it is often called that. Deformation is directed outward, producing convex parts, and the forming proceeds from the centre of the geometry outward in small z-increments [^R0405][^R0492][^R0494].

# Key facts

### Support configuration
- A supporting tool contacts the bottom surface at the centre; the process is called positive ISF because deformation is directed outward, producing convex parts [^R0405].
- TPIF can use a partial die or a full die (a replica of the part) as the support; the full die case uses a fixed die shaped like the part [^R0405][^R0492][^R0494][^R0269].
- The specific-die variant is also called positive incremental forming, while other variants are negative incremental forming [^R0358].
- A support plate under the blank prevents twisting of the shape about the partial die and gives back pressure on the strip [^R0492].
- The support tooling is unique to the component, can be prepared conveniently and cheaply [^R0405].

### Motion
- In TPIF the blankholder descends with the tool [^R0492].
- The perimeter moves vertically synchronously with the punch while the product is supported at its centre, so contours are drawn from inside outwards [^R0494].

### Advantages and performance
- TPIF with partial or full die support has been shown to enhance formability, but it needs further investigation [^R0405].
- TPIF is considered more suitable than single-point forming for complex part shapes [^R0405].
- The support allows plane-strain deformation that produces sharp angles and edges [^R0405].
- The die gives better geometrical accuracy than SPIF, and TPIF with a supporting die produces more uniform thickness and higher geometric accuracy [^R0405].
- The second supporting tool reduces the pillow effect compared with single-point forming [^R0405].
- Extra motion of the fixing grip in TPIF with a counter tool improves drawpiece accuracy [^R0358].
- Reducing the gap between two forming tools in TPIF was patented by Ford to improve dimensional accuracy [^R0405].

### Costs and limitations
- Because of the die support, cost and production time rise and design flexibility drops [^R0405].
- The die-supported process makes the process more complex and requires higher investment and special installation [^R0405].

### History
- TPIF was introduced by Powell and Andrew and developed by Matsubara for quick, inexpensive low-volume asymmetric parts [^R0492].
- Two point incremental forming was first presented by Matsubara in 1994 and patented in Japan (filed 1993, issued 1995); most later patents refer to it [^R0494].

# Practical guidance
- Use a full die mainly to help create complex shapes; a partial die is an alternative support [^R0494].
- Where accuracy matters, use a supporting die or counter tool, accepting the higher cost and set-up complexity [^R0405].

# Related concepts

- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [single point incremental forming](/process_design_simulation/single-point-incremental-forming.md)
- [blank holder](/tooling_equipment/blank-holder.md)
- [double-sided incremental sheet forming](/tooling_equipment/double-sided-incremental-sheet-forming.md)
- [plane strain](/plasticity/plane-strain.md)
- [thickness distribution](/quality_defects/thickness-distribution.md)
- [geometric accuracy](/quality_defects/geometric-accuracy.md)
- [pillow effect](/quality_defects/pillow-effect.md)
- [hybrid incremental forming](/process_design_simulation/hybrid-incremental-forming.md)
- [asymmetric incremental sheet forming](/process_design_simulation/asymmetric-incremental-sheet-forming.md)
- [backward bulge forming](/process_design_simulation/backward-bulge-forming.md)
- [kinematic incremental sheet forming](/process_design_simulation/kinematic-incremental-sheet-forming.md)

[^R0269]: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach (2014), p. 1
[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 11, 12
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 24, 25, 37, 39, 45, 130, 135, 136, 263, 264, 278, 282
[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 3, 6
[^R0494]: The technology of Incremental Sheet Forming: A brief review of the history (2010), p. 3, 6, 7, 16, 17
