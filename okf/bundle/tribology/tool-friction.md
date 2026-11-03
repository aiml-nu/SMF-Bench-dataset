---
type: Phenomenon
title: tool friction
description: Friction at the tool-sheet interface influences strain localization, necking and surface finish in forming operations.
tags:
- friction
- tool-sheet interface
- strain localization
- necking
- surface finish
- rafft
sources:
- id: R0146
  resource: /references/R0146.md
  title: Rapid Freeform Sheet Metal Forming Technology (RAFFT)
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tool friction is the frictional force arising at the interface between the forming tool and the sheet metal during forming. Its direction relative to the groove or neck determines whether it delays or accelerates strain localization. In incremental and RAFFT-type forming, friction between the forming stylus and the sheet is also a factor in surface quality.

# Key facts
- Friction forces directed toward the groove delay strain localization and increase the limit strain outside the neck [^R0456]
- Friction at the border between punch and die contact zones can accelerate strain concentration and initiate necking [^R0456]
- Other friction directions are noted to accelerate localization, in contrast to the delaying effect of friction directed toward the groove [^R0456]
- RAFFT development includes advanced forming tools with reduced friction to improve surface finish [^R0146]

# Practical guidance
- Reduce friction between the forming stylus and the sheet in RAFFT tools to improve surface finish [^R0146]

# Related concepts

- [surface roughness](/quality_defects/surface-roughness.md)
- [strain localization](/formability_failure/strain-localization.md)
- [limit strain](/formability_failure/limit-strain.md)
- [tool pressure](/tooling_equipment/tool-pressure.md)

[^R0146]: Rapid Freeform Sheet Metal Forming Technology (RAFFT) (), p. 2
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 227, 228
