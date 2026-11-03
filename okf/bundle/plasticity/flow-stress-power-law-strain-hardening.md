---
type: Model
title: flow stress power law strain hardening
description: Flow stress of a material described as a power law in plastic strain, with strength coefficient K and strain-hardening exponent n, which can be identified from a partial shearing test by FEA.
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

Flow stress of a material described as a power law in plastic strain, with strength coefficient K and strain-hardening exponent n, which can be identified from a partial shearing test by FEA.

# Key facts

- For a power law strain-hardening material, the flow stress relationship (K and n values) can be obtained from a measured load-stroke curve in a partial shearing test, using simulation graphs to read n first and then K.[^R0317]
- The partial shearing test is described as cheap and rapid for sheet or plate materials because flat pieces can be tested without elaborate specimen preparation.[^R0317]

# Equations

- $\sigma = K\varepsilon^{n}$ — Flow stress sigma as a function of effective plastic strain epsilon, with strength coefficient K and strain-hardening exponent n.[^R0317]

# Related concepts

- [shearing test](/testing_characterisation/shearing-test.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [compression test](/testing_characterisation/compression-test.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 277, 278
