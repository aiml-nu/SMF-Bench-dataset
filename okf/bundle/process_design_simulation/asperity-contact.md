---
type: Phenomenon
title: asperity contact
description: Real contact between rough surfaces occurs only at discrete asperity microcontacts whose sizes follow a power-law distribution; the real contact area is a small fraction of the apparent area.
tags: []
sources:
- id: R0078
  resource: /references/R0078.md
  title: Continuum framework for multiscale contact mechanics of elastic-plastic fractal interfaces with intervening boundary film
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Real contact between rough surfaces occurs only at discrete asperity microcontacts whose sizes follow a power-law distribution; the real contact area is a small fraction of the apparent area.

# Key facts

- Real contact area is typically only a small fraction of the apparent contact area, by an order of magnitude or more in the reported fractal interface.[^R0078]
- As global surface interference decreases with increasing load, small asperities plastically flatten and transfer load to larger asperities, so neighbouring microcontacts coalesce into broader patches without explicit interaction forces.[^R0078]
- Contact pressure at asperities is set by the local interference, with asperity size distribution governed by a power law in the truncated microcontact area.[^R0078]

# Equations

- $A_r=\int_0^{a'_L} a' n(a')\,da'=\frac{D-1}{3-D}a'_L$ — Total truncated real contact area of the fractal surface; a'_L largest truncated microcontact area, D fractal dimension, n(a') microcontact size distribution.[^R0078]

# Related concepts

- [fractal surface topography](/process_design_simulation/fractal-surface-topography.md)
- [elastic contact](/plasticity/elastic-contact.md)
- [plastic contact](/plasticity/plastic-contact.md)
- [real contact area](/tribology/real-contact-area.md)

[^R0078]: Continuum framework for multiscale contact mechanics of elastic-plastic fractal interfaces with intervening boundary film (2026), p. 4, 6, 9, 10
