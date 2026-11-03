---
type: Property
title: build orientation
description: The direction in which an additively manufactured part is built, and how part placement relative to the build platform affects microstructure, plastic behaviour and build success.
tags:
- additive manufacturing
- build orientation
- microstructure
- anisotropy
- lpbf
- print time
sources:
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0145
  resource: /references/R0145.md
  title: Large Scale Metal Additive Manufacturing for Stamping Dies (ORNL/TM-2022/2583, CRADA final report)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Build orientation is the direction in which an additively manufactured part is built and, more broadly, how the part is positioned relative to the robot and build table. The chosen orientation changes the microstructure of the part, which in turn alters its directional plastic behaviour. Positioning also affects whether a build succeeds and how long it takes to print.

# Key facts
- Laser powder bed fusion (LPBF) SS316L built along XY, ZX and Z orientations exhibits different plastic behaviour because of microstructural differences between the orientations [^R0100].
- As a rule of thumb, placing the longest axis of the part in the vertical z-direction has produced the most successful builds [^R0145].

# Practical guidance
- As a rule of thumb, orient the longest axis of the part along the vertical z-direction to maximise build success [^R0145].

# Related concepts

- [laser powder bed fusion](/tooling_equipment/laser-powder-bed-fusion.md)
- [anisotropy](/plasticity/anisotropy.md)
- [additive manufacturing](/tooling_equipment/additive-manufacturing.md)

[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 197
[^R0145]: Large Scale Metal Additive Manufacturing for Stamping Dies (ORNL/TM-2022/2583, CRADA final report) (2022), p. 9
