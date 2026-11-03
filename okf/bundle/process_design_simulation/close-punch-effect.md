---
type: Phenomenon
title: close punch effect
description: Interaction effects between neighbouring punch deformations that reduce the effectiveness of later punches near previously deformed locations.
tags: []
sources:
- id: R0266
  resource: /references/R0266.md
  title: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Interaction effects between neighbouring punch deformations that reduce the effectiveness of later punches near previously deformed locations.

# Key facts

- Close punch effect 1: the more prior punches near a location, the less shape change a given punch produces there, so a larger stroke is needed; this effect barely grows beyond 4 prior punches.[^R0266]
- Close punch effect 2: punches within about 5 mm (about 50 nodes) can reduce curvature at a previously deformed location by about 0.008 per mm over 50 steps, making overpunching easier.[^R0266]
- A stroke of 2.1 mm reaches the forming goal at the first punch, while at least 3.6 mm is needed to overcome close punch effect 2; 19 strokes from 2.1 to 3.9 mm in 0.1 mm steps were used.[^R0266]

# Related concepts

- [rubber-tool forming](/tooling_equipment/rubber-tool-forming.md)
- [overpunching](/quality_defects/overpunching.md)
- [punch stroke](/process_design_simulation/punch-stroke.md)

[^R0266]: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning (2024), p. 7
