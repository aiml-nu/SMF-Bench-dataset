---
type: Property
title: blank size
description: Blank size is the flat blank dimension obtained by unfolding a bent part using bend allowances, and it governs offal and material cost.
tags:
- blank size
- bend allowance
- unfolding
- blanking
- offal
- sheet metal
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Blank size is the flat blank dimension obtained by unfolding the bent part, using bend allowances that depend on the part shape. It determines the amount of offal and the material cost in stamping. It is also the strip width required for a roll formed section, calculated from the mean material thickness.

# Key facts
- Blank size depends on bend width, leg lengths, bend angle, bend radius and bend allowance [^R0402].
- Blank unfolding is performed by unfolding each bend in turn using a matrix transformation in a CAD API [^R0402][^R0402].
- Blank size and dimensions are calculated for mean thickness; at tolerance limits of thickness, some dimensions become smaller and others larger [^R0490].
- Blank size can be reduced when formability is well understood; potential savings from formability analysis include reduced blank size, offal and sheet thickness in non-critical stampings [^R0456].

# Practical guidance
- Reducing blank size through formability analysis is most applicable to non-critical stampings [^R0456].

# Related concepts

- [bend allowance](/springback_residual/bend-allowance.md)
- [offal](/economics_sustainability/offal.md)
- [material thickness tolerance](/quality_defects/material-thickness-tolerance.md)
- [roll gap](/tooling_equipment/roll-gap.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 253, 266
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 25
[^R0490]: Roll Forming Handbook (2005), p. 72
