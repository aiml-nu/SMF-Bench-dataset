---
type: Property
title: taper
description: Gradual diameter change along a length, expressed as taper per inch or per foot, computed from large and small diameters and length.
tags: []
sources:
- id: R0328
  resource: /references/R0328.md
  title: 'TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Gradual diameter change along a length, expressed as taper per inch or per foot, computed from large and small diameters and length.

# Key facts

- Taper per inch equals the difference between the larger diameter D and smaller diameter d divided by the taper length L; taper per foot is taper per inch times 12.[^R0328]
- A taper of 0.5 inch per foot corresponds to a compound rest angle of about 2.38 degrees.[^R0328]

# Equations

- $TPI = \frac{D - d}{L}, \quad TPF = TPI \times 12$ — Taper per inch from larger diameter D, smaller diameter d and taper length L in inches; taper per foot TPF.[^R0328]
- $\theta = \tan^{-1}\left(\frac{TPF}{24}\right)$ — Compound rest setting angle theta from taper per foot (half-angle relation, since TPF divided by 24 equals tan of half angle).[^R0328]

# Related concepts

- [taper turning using tailstock setover](/tooling_equipment/taper-turning-using-tailstock-setover.md)
- [taper attachment](/tooling_equipment/taper-attachment.md)

[^R0328]: TO 34-1-10 Technical Manual: Machining Equipment and Fundamentals (2025), p. 126, 127, 129, 130
