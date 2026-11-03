---
type: Property
title: cumulative strain severity
description: Accumulated severity of strain across drawing stages since the last heat treatment; must stay below a material-based limit.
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

Accumulated severity of strain across drawing stages since the last heat treatment; must stay below a material-based limit.

# Key facts

- Strain severity must not exceed the limit Emax, which depends on material properties; for stainless steel 304 Emax = 1.9.[^R0402]
- The strain severity factor per stage is computed from the ratio of successive corner radii, and cumulative severity is the sum since the last heat treatment.[^R0402]

# Equations

- $e_i = \frac{1}{2}\left(\frac{r_{c,i-1}}{r_{c,i}} + 1\right)$ — strain severity factor at stage i[^R0402]
- $E_i = \sum_{j=l+1}^{i} e_j < E_{max}$ — cumulative strain severity since last heat treatment l, must be below limit E_max[^R0402]

# Related concepts

- [drawing rate limit](/formability_failure/drawing-rate-limit.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [multistage deep drawing of box-shaped parts](/process_design_simulation/multistage-deep-drawing-of-box-shaped-parts.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 141, 147
