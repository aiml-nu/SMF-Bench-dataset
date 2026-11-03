---
type: Model
title: brick wall model
description: Franklin et al. computational model of rolling contact fatigue that represents material as discrete bricks failing by ductility exhaustion.
tags: []
sources:
- id: R0023
  resource: /references/R0023.md
  title: 'Wear modeling and friction-induced noise: A review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Franklin et al. computational model of rolling contact fatigue that represents material as discrete bricks failing by ductility exhaustion.

# Key facts

- In the brick model, failure begins when maximum shear stress exceeds shear yield stress; failure occurs when accumulated shear strain in a brick exceeds a critical threshold, initiating cracks that remove material.[^R0023]
- Brick element size is a key trade-off: smaller bricks improve accuracy but raise computational cost, while larger bricks oversimplify material behaviour.[^R0023]

# Related concepts

- [rolling contact fatigue](/quality_defects/rolling-contact-fatigue.md)

[^R0023]: Wear modeling and friction-induced noise: A review (2026), p. 19
