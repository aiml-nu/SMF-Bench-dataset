---
type: Model
title: modified Wang method
description: Proposed necking criterion that tracks the height change of the central point relative to its two adjacent points using surface topography from DIC.
tags: []
sources:
- id: R0507
  resource: /references/R0507.md
  title: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Proposed necking criterion that tracks the height change of the central point relative to its two adjacent points using surface topography from DIC.

# Key facts

- Before necking the central point of the strain zone lies above the line joining its adjacent points; after necking it lies below, and the transition marks the onset of localized necking.[^R0507]
- The height difference parameter delta z shows a linear phase followed by a rapid increase; the intersection of the two fitted lines defines the initial necking time.[^R0507]
- In the Nakajima test the modified Wang method gave higher limit strains than the time and position dependent criteria and was judged closer to the onset of localized necking.[^R0507]
- For materials with a short time from necking to fracture the change in delta z is very small, so the method may deviate.[^R0507]

# Equations

- $\Delta z = \frac{z_1 - z_3}{y_1 - y_3} y_2 + \frac{z_3 - z_1}{y_1 - y_3} y_1 - z_2$ — Height of the central point P2 above the line joining adjacent points P1 and P3; y and z are point coordinates; positive before necking and negative after.[^R0507]

# Related concepts

- [necking criterion](/formability_failure/necking-criterion.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [localized necking](/formability_failure/localized-necking.md)

[^R0507]: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria (2021), p. 10, 11, 12, 13
