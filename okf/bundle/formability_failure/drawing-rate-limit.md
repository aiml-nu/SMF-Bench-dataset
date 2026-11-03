---
type: Property
title: drawing rate limit
description: Maximum allowable reduction ratio of corner radius per drawing stage, depending on material and number of stages since last heat treatment.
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

Maximum allowable reduction ratio of corner radius per drawing stage, depending on material and number of stages since last heat treatment.

# Key facts

- For the first and second stages after heat treatment, typical limits m0 and m1 are tabulated for common materials.[^R0402]
- For the third and later stages the drawing rate limit increases by 0.02 per stage: m_n = m_{n-1} + 0.02 for n greater than 1.[^R0402]
- For stainless steel 304 of 1 mm thickness the case study used m0 = 0.5 and m1 = 0.8.[^R0402]

# Equations

- $m_n = m_{n-1} + 0.02 \quad (n > 1)$ — drawing rate limit after n stages since heat treatment, approximated after Tisza[^R0402]

# Related concepts

- [corner radius in box drawing](/process_design_simulation/corner-radius-in-box-drawing.md)
- [multistage deep drawing of box-shaped parts](/process_design_simulation/multistage-deep-drawing-of-box-shaped-parts.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 141, 147
