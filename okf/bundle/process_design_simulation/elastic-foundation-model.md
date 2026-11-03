---
type: Model
title: elastic foundation model
description: Simplified contact model (Winkler type) ignoring mutual influence between surface points; fast but approximate, needs calibration.
tags: []
sources:
- id: R0029
  resource: /references/R0029.md
  title: 'Interface modeling: friction and wear'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Simplified contact model (Winkler type) ignoring mutual influence between surface points; fast but approximate, needs calibration.

# Key facts

- The Winkler elastic foundation model computes pressure distribution quickly by ignoring the mutual influence between points in the contact; a brush model is the analogue for tangential loading.[^R0029]
- The elastic foundation model must be calibrated, e.g. against analytical solutions for standard nonconformal smooth contacts or detailed numerical contact simulations.[^R0029]
- For rough surface contact the elastic foundation model is not accurate enough for actual contact stresses and areas but may be adequate where contact stiffness is of interest.[^R0029]

# Related concepts

- [contact stiffness](/tribology/contact-stiffness.md)
- [real contact area](/tribology/real-contact-area.md)
- [microslip](/tribology/microslip.md)

[^R0029]: Interface modeling: friction and wear (2009), p. 14, 24, 28
