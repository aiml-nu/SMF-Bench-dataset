---
type: Operation
title: adaptive span method
description: Curvature estimation technique that selects, at each point, the longest fitting span whose circle-fit RMS error stays within a tolerance, giving stable curvature under noise.
tags: []
sources:
- id: R0512
  resource: /references/R0512.md
  title: A robust prediction method of surface deflection using stoning simulation and curvature analysis
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Curvature estimation technique that selects, at each point, the longest fitting span whose circle-fit RMS error stays within a tolerance, giving stable curvature under noise.

# Key facts

- The span is expanded when the circle fit error is below the fitting tolerance and reduced otherwise, finding the longest span fitted as a circle within tolerance.[^R0512]
- Under 0.5 mm random noise the adaptive span gave results similar to noise-free data, whereas a fixed 3-point span was very different.[^R0512]
- Using the unscratched region length as the upper span limit and a fraction of the deflection length as the lower limit reduces computation and removes the need for heuristic limits.[^R0512]
- The adaptive span requires more computing resources than the fixed span method but is affordable with modern computers.[^R0512]

# Related concepts

- [curvature analysis](/testing_characterisation/curvature-analysis.md)
- [circle fitting](/testing_characterisation/circle-fitting.md)
- [fixed span method](/testing_characterisation/fixed-span-method.md)
- [stoning simulation](/testing_characterisation/stoning-simulation.md)

[^R0512]: A robust prediction method of surface deflection using stoning simulation and curvature analysis (2015), p. 3, 5, 6
