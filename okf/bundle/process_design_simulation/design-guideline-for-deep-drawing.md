---
type: Practice
title: design guideline for deep drawing
description: Rules of thumb for deep-drawn part geometry (depth, radii, thickness ratio) and material anisotropy to avoid wrinkling, thinning and fracture.
tags:
- deep drawing
- design guideline
- draw radius
- draw ratio
- anisotropy
- wrinkling
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
This concept collects practical rules of thumb for designing deep-drawn parts. The rules cover part depth relative to diameter, thickness-to-diameter ratio, draw radii, rectangular part proportions, and material selection by anisotropy. Following them is intended to avoid wrinkling, thinning and fracture.

# Key facts

### Part proportions
- Depth and length of a deep-drawn part should exceed half its diameter [^R0402].
- A thickness-to-diameter ratio of at least about one percent is preferred, since a lower ratio may cause wrinkling [^R0402].

### Radii and metal flow
- When the draw radius is too small, excessive thinning or fracture occurs at the cup bottom [^R0402].
- Increasing the die radius or blank diameter allows easier metal flow [^R0402].
- Large draw ratios require long, thin punches that are prone to breakage and raise die maintenance cost [^R0402].

### Rectangular parts
- For rectangular parts, draw depth should be limited to about 7 times the corner radius [^R0402].
- Draw and vertical corner radii should each be about 5 times the sheet thickness [^R0402].

### Material selection
- Suitability of drawing material should be judged from its coefficient of normal anisotropy [^R0402].

# Equations
- Thickness-to-diameter ratio guideline: $t/D \geq 0.01$, where $t$ is sheet thickness and $D$ is part diameter [^R0402].
- Rectangular depth limit: $h \leq 7 r_c$, where $h$ is draw depth and $r_c$ is corner radius [^R0402].
- Corner radius guideline: $r \approx 5t$, where $r$ is draw or vertical corner radius and $t$ is sheet thickness [^R0402].

# Practical guidance
- Increase die radius or blank diameter when the draw radius is too small to reduce thinning and fracture at the cup bottom [^R0402].
- Avoid large draw ratios where possible, because they need long thin punches that break easily and increase die maintenance cost [^R0402].
- Keep the thickness-to-diameter ratio at or above about one percent to reduce wrinkling risk [^R0402].
- Limit rectangular draw depth to about 7 times the corner radius [^R0402].
- Select drawing material by its coefficient of normal anisotropy [^R0402].

# Related concepts

- [deep drawing](/process_design_simulation/deep-drawing.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [anisotropy](/plasticity/anisotropy.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 62, 63
