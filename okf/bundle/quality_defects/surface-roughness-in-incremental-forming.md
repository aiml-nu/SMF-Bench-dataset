---
type: Phenomenon
title: surface roughness in incremental forming
description: Surface roughness in single point incremental forming is driven by the vertical step size, tool radius, wall angle, lubrication and toolpath style, and appears as ridges at each step.
tags:
- incremental forming
- surface roughness
- step size
- lubrication
- toolpath
- sheet metal
sources:
- id: R0492
  resource: /references/R0492.md
  title: Asymmetric Single Point Incremental Forming of Sheet Metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Surface roughness in single point incremental forming (SPIF) describes the texture of the formed wall, which is dominated by ridges left where successive tool contours meet. It is governed by the vertical step size, tool radius, wall angle, lubrication and toolpath style. The notes report these influences from specific trials on sheet metal.

# Key facts

### Ridges and step size
- Ridges form on the formed surface because of the vertical pitch (step size) between successive tool contours [^R0492]
- Surface roughness Rz increases with larger vertical pitch size and with steeper wall (draw) angles, measured on 1.5 mm AA 1100 with tool diameters of 5 mm and 15 mm [^R0492]

### Toolpath style
- Contour milling style toolpaths leave marks at layer transitions and create force peaks [^R0492]
- Surface quality with contour toolpaths depends on tool radius, step size, slope angle, lubrication system and spindle speed [^R0492]
- A spiral toolpath with continuous incremental descent avoids step-down marks on the product surface [^R0492]

### Lubrication
- Lubrication is necessary to obtain a smooth surface [^R0492]
- In one test, a grease-lubricated pyramid at 1000 rpm gave Ra 1.24 mm, versus Ra 9.42 mm for an unlubricated sphere [^R0492]
- Lubricant type did not appear to matter in the same test [^R0492]

# Practical guidance
- Use a spiral toolpath with continuous incremental descent to avoid step-down marks on the product surface [^R0492]
- Apply lubrication, since it is necessary for a smooth surface [^R0492]
- Keep the vertical pitch small and limit steep wall angles, since roughness Rz rises with both [^R0492]

# Related concepts

- [step size](/process_design_simulation/step-size.md)
- [wall angle](/formability_failure/wall-angle.md)
- [lubrication](/tribology/lubrication.md)
- [spiral toolpath](/process_design_simulation/spiral-toolpath.md)

[^R0492]: Asymmetric Single Point Incremental Forming of Sheet Metal (2005), p. 12, 14, 16, 17
