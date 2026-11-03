---
type: Property
title: grain direction
description: Rolling direction of sheet metal, which affects strength, bendability, cracking risk and springback depending on bend orientation.
tags:
- grain direction
- rolling direction
- bendability
- cracking
- springback
- sheet metal
sources:
- id: R0150
  resource: /references/R0150.md
  title: Metal stamping (Lecture 2)
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0232
  resource: /references/R0232.md
  title: 'Sheet Metal Gauge Chart: Complete Thickness Reference for Steel, Aluminum & Stainless'
- id: R0248
  resource: /references/R0248.md
  title: 'Ultimate Guide to Metal Bending Tools: DIY and Commercial Options'
- id: R0393
  resource: /references/R0393.md
  title: 'Factors Affecting on Springback in Sheet Metal Bending: A Review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Grain direction is the rolling direction of sheet metal. It affects both the strength and the bendability of the sheet, and the orientation of a bend relative to it influences cracking risk. Grain direction also changes yield strength across different orientations, which affects springback.

# Key facts

### Strength and specification
- The grain direction of rolled sheet metal affects both its strength and its bendability [^R0150].
- Grain direction is often specified on the part drawing [^R0150].

### Cracking risk
- Bending parallel to the grain makes cracking more likely because grain boundaries can separate, especially in aluminum and some stainless steels [^R0213].
- Bending parallel to the rolling grain increases cracking risk, so the minimum bend radius should be increased by 50 percent for aluminum and stainless steel [^R0232].
- Bending across the grain gives cleaner bends with less cracking risk [^R0213].
- Positioning the bend line perpendicular to the visible rolling grain direction greatly minimizes the risk of cracking during bending [^R0248].

### Springback
- Sheet with grain directions of 0, 45 and 90 degrees have different yield strengths, and springback changes gradually with grain direction [^R0393].
- Grain direction affects springback because yield strength varies along different grain directions [^R0393].

# Practical guidance
- Mark the rolling direction on drawings, since it affects strength and bendability [^R0150].
- Place bend lines perpendicular to the rolling grain to reduce the risk of cracking [^R0248][^R0213].
- If a bend must run parallel to the grain in aluminum or some stainless steels, increase the minimum bend radius by 50 percent [^R0232].

# Related concepts

- [springback](/springback_residual/springback.md)
- [forming](/formability_failure/forming.md)
- [outside bend cracking](/quality_defects/outside-bend-cracking.md)
- [ductility](/formability_failure/ductility.md)
- [minimum bend radius](/formability_failure/minimum-bend-radius.md)
- [cracking](/quality_defects/cracking.md)
- [bend radius limit](/formability_failure/bend-radius-limit.md)
- [yield strength](/plasticity/yield-strength.md)

[^R0150]: Metal stamping (Lecture 2) (), p. 6
[^R0213]: Metal Bending 101: A Guide To Precision Sheet Bending (), p. 20, 33
[^R0232]: Sheet Metal Gauge Chart: Complete Thickness Reference for Steel, Aluminum & Stainless (2026), p. 8
[^R0248]: Ultimate Guide to Metal Bending Tools: DIY and Commercial Options (), p. 20
[^R0393]: Factors Affecting on Springback in Sheet Metal Bending: A Review (2014), p. 4, 5
