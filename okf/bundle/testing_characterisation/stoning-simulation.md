---
type: Test Method
title: stoning simulation
description: Virtual replication of hand stoning with a rigid oil whetstone scratching the panel surface section by section to reveal unscratched regions that indicate surface deflection.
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

Virtual replication of hand stoning with a rigid oil whetstone scratching the panel surface section by section to reveal unscratched regions that indicate surface deflection.

# Key facts

- Stoning simulation mimics scratching of a panel surface by an oil whetstone, with panel and whetstone assumed rigid.[^R0512]
- Stoning simulation is performed section-wise on equally spaced parallel sections along a scanning direction; scratched regions are the superposition of contact regions and unscratched regions have a depth from the normal distance to the line joining their endpoints.[^R0512]
- Stoning simulation is robust to noise in section data and is much faster than curvature analysis, but only gives qualitative quantification because it assumes a symmetrical section shape.[^R0512]
- In the verification case a virtual whetstone of 150 mm length was used; the unscratched region overlapped closely with the negative curvature-difference region including the minimum.[^R0512]

# Related concepts

- [surface deflection](/springback_residual/surface-deflection.md)
- [curvature analysis](/testing_characterisation/curvature-analysis.md)

[^R0512]: A robust prediction method of surface deflection using stoning simulation and curvature analysis (2015), p. 2, 5, 6, 7
