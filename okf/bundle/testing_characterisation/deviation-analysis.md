---
type: Test Method
title: deviation analysis
description: Comparison of scanned formed surface with target surface by computing point-to-surface distances on aligned models to produce a colour deviation map.
tags: []
sources:
- id: R0270
  resource: /references/R0270.md
  title: Forming Strategies for Robotic Incremental Sheet Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Comparison of scanned formed surface with target surface by computing point-to-surface distances on aligned models to produce a colour deviation map.

# Key facts

- Deviation is computed by aligning the scanned surface with the target surface, selecting 2000 target vertices and finding the closest scan points, then taking their distances as deviation values.[^R0270]
- The deviation map shows the most inaccurate regions at the part outline when no global support is used.[^R0270]

# Related concepts

- [3d scanning](/testing_characterisation/3d-scanning.md)
- [compensation method](/process_design_simulation/compensation-method.md)
- [support strategy](/tooling_equipment/support-strategy.md)

[^R0270]: Forming Strategies for Robotic Incremental Sheet Forming (2022), p. 5, 6
