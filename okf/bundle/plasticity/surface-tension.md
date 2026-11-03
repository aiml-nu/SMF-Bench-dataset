---
type: Property
title: surface tension
description: Surface tension is the capillary force at a liquid skin that can resist melt outflow and also governs how lubricants wet and spread to the contact area.
tags:
- surface tension
- capillary
- melt layer
- lubricant wetting
- starvation pressure
- sheet metal forming
sources:
- id: R0355
  resource: /references/R0355.md
  title: Dynamic Phenomena and Quality Defects in Laser Cutting
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Surface tension is the capillary force of a liquid skin. In the melt layer it acts at the bottom of the molten layer and can resist outflow, governing intermittent ejection [^R0355]. As a surface energy effect, it also controls how a lubricant wets and reaches the contact area [^R0490].

# Key facts

### Melt outflow
- Surface tension at the bottom of the liquid layer is much larger than the hydrostatic pressure in the melt, so melt cannot leave continuously and the flow reverses into a closed loop [^R0355].
- The surface tension pressure is 2σ/r with r approximately equal to s/2; an upper limit of the starvation pressure is about 100000 N/m2, while the hydrostatic pressure is about 1000 N/m2 [^R0355].

### Lubricant wetting
- Reduced surface tension allows the lubricant to reach the contact area more evenly and quickly [^R0490].
- Fatty esters and fatty acids are added to oils to reduce surface tension [^R0490].

# Equations
- $p_{\sigma}=\frac{2\sigma}{r}$ is the surface tension pressure across the bottom skin [^R0355], where $p_{\sigma}$ is the surface tension pressure, $\sigma$ is the surface tension, and $r$ is the radius of curvature (about $s/2$) [^R0355].

# Practical guidance
- Adding fatty esters or fatty acids to oils reduces surface tension and helps the lubricant reach the contact area more evenly and quickly [^R0490].

# Related concepts

- [starvation pressure](/quality_defects/starvation-pressure.md)
- [striation](/quality_defects/striation.md)
- [dross](/quality_defects/dross.md)
- [wetting](/tribology/wetting.md)

[^R0355]: Dynamic Phenomena and Quality Defects in Laser Cutting (2011), p. 3
[^R0490]: Roll Forming Handbook (2005), p. 197, 198
