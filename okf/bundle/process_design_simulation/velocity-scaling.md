---
type: Operation
title: velocity scaling
description: Simulation speed-up by increasing punch speed, which shortens cycle time but alters material strain rate and can cause unrealistic thinning.
tags: []
sources:
- id: R0155
  resource: /references/R0155.md
  title: Virtual Die Tryout of Miniature Stamping Parts
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Simulation speed-up by increasing punch speed, which shortens cycle time but alters material strain rate and can cause unrealistic thinning.

# Key facts

- Velocity scaling increases the punch speed to reduce simulated cycle time but directly changes the material strain rate.[^R0155]
- Large velocity increases can produce a spurious thinning phenomenon that does not agree with real die tryout in drawing problems.[^R0155]

# Related concepts

- [mass scaling](/process_design_simulation/mass-scaling.md)
- [strain rate](/rate_temperature/strain-rate.md)
- [thinning](/formability_failure/sheet-thinning.md)

[^R0155]: Virtual Die Tryout of Miniature Stamping Parts (2003), p. 4
