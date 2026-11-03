---
type: Property
title: strain-hardening exponent in shearing
description: Power-law hardening exponent n can be deduced from the stroke at the peak punch load in shearing, which depends only on n.
tags: []
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Power-law hardening exponent n can be deduced from the stroke at the peak punch load in shearing, which depends only on n.

# Key facts

- In shearing simulations with power law materials, the stroke at peak load depends only on n and is independent of strength coefficient K.[^R0317]
- For a constant K, decreasing n raises the peak punch load in shearing.[^R0317]

# Equations

- $\sigma = K\varepsilon^{n}$ — Power law flow stress, with K the strength coefficient and n the strain-hardening exponent[^R0317]

# Related concepts

- [flow stress](/plasticity/flow-stress.md)
- [partial shearing test](/testing_characterisation/partial-shearing-test.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 263, 276
