---
type: Property
title: corner radius in box drawing
description: The corner radius of a box part governs drawing severity, since material at the corners behaves like a cylindrical part during drawing.
tags: []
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

The corner radius of a box part governs drawing severity, since material at the corners behaves like a cylindrical part during drawing.

# Key facts

- At the four corners the material behaves like a cylindrical part during drawing, so corner radius strongly affects drawing severity.[^R0402]
- The corner radius at stage i is limited by the drawing rate limit: the ratio of successive corner radii must not be below the drawing rate limit for that stage.[^R0402]
- The initial blank corner radius is computed from the part geometry and flange and bottom radii to avoid ear formation.[^R0402]

# Equations

- $m_n \le \frac{r_{c,i}}{r_{c,i-1}}$ — m_n is the drawing rate limit after n drawing stages since the last heat treatment, r_{c,i} is corner radius at stage i[^R0402]

# Related concepts

- [drawing rate limit](/formability_failure/drawing-rate-limit.md)
- [cumulative strain severity](/formability_failure/cumulative-strain-severity.md)
- [multistage deep drawing of box-shaped parts](/process_design_simulation/multistage-deep-drawing-of-box-shaped-parts.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 140, 141
