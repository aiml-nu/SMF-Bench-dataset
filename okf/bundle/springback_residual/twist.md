---
type: Defect
title: twist
description: Twist is the rotation of a formed part's cross sections relative to each other along its length axis, arising from torsion couples, unequal strip lengths, or excessive forming pressure.
tags:
- twist
- springback
- residual stress
- roll forming
- distortion
- straightening
sources:
- id: R0452
  resource: /references/R0452.md
  title: Springback (AHSS Application Guidelines)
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
Twist is the relative rotation of cross sections along a part's axis, producing a corkscrew-like distortion. In sheet metal forming it develops when unbalanced springback and residual stresses form a torsion couple that rotates one end of the part relative to the other. In roll forming it is the rotation of an asymmetrical section along its length, often caused by excessive forming pressure or length differences between the center and edges [^R0452][^R0490][^R0491][^R0481].

# Key facts

### Causes
- Unbalanced springback and residual stresses form a force couple that rotates one end of the part relative to the other [^R0452].
- Length differences between center and edges, cross embossing, or excessive edge pressure can rotate the product about its length axis [^R0491].
- Cross-embossing the center of a panel shortens the center; the longer edges then cause twist, which increases with deeper embossing, thinner material, or higher strength and lower elongation material [^R0491].
- Too much pressure at both edges elongates the strip edges and causes twist [^R0491].
- Uneven blank placement, lubrication, die polish, blank holder pressure, press misalignment, or worn draw beads cause uneven draw-in and twist, even in symmetric parts [^R0452].
- Twist often results from excessive forming pressure [^R0481].
- Straightening camber or twist in the strip can induce twist in the product [^R0491].

### Susceptibility
- Long, thin parts with low torsional stiffness, unsymmetrical parts, wide flanges, high sidewalls, and sudden cross-section changes are more prone to twist [^R0452].
- Twisting potential increases with advanced high-strength steel (AHSS) [^R0452].
- Rolls are normally designed assuming the incoming material has no twist; an asymmetrical section leaves the last pass twisted even when the starting strip is flat [^R0490].

### Acceptance limit
- Twist is generally held to less than 5 in. in 3 m (10 ft) [^R0481].

### Correction methods
- Pretwisting the strip in the opposite direction can reduce twist, but only suits certain thickness-to-width ratios and strengths, and needs space to twist [^R0490].
- Countertwisting the product gradually from pass to pass, as in Z sections, is a common method [^R0490].
- The most frequently used method is an adjustable straightener after the last pass [^R0490].

# Practical guidance
- Reduce twist by adding ribs or beads, equalising forming depth, optimising blank shape, minimising flange length, and modifying the trim sequence [^R0452].
- Run the product as straight as possible before installing the straightener [^R0491].

# Equations
No equations are given in the source notes.

# Related concepts

- [springback](/springback_residual/springback.md)
- [camber](/quality_defects/camber.md)
- [residual stress](/springback_residual/residual-stress.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [bow](/quality_defects/bow.md)
- [edge waviness](/quality_defects/edge-waviness.md)
- [straightener](/tooling_equipment/straightener.md)

[^R0452]: Springback (AHSS Application Guidelines) (2021), p. 6, 7, 10
[^R0481]: Contour Roll Forming (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 10
[^R0490]: Roll Forming Handbook (2005), p. 76
[^R0491]: Roll Forming Handbook (2005), p. 131
