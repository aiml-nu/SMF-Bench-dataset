---
type: Model
title: TriboForm friction model
description: Physically based four-dimensional friction model giving friction as a function of contact pressure, plastic strain, sliding velocity and interface temperature, imported into FE codes via a friction file.
tags: []
sources:
- id: R0471
  resource: /references/R0471.md
  title: 'Friction and lubrication modelling in sheet metal forming: Influence of lubrication amount, tool roughness and sheet coating on product quality'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Physically based four-dimensional friction model giving friction as a function of contact pressure, plastic strain, sliding velocity and interface temperature, imported into FE codes via a friction file.

# Key facts

- The four-dimensional friction matrix is fitted to a model and stored in a friction file for use in large forming simulations.[^R0471]
- The friction file is read by a plug-in in AutoForm to replace the constant friction coefficient.[^R0471]

# Related concepts

- [friction coefficient](/tribology/friction-coefficient.md)
- [tribology system](/tribology/tribology-system.md)
- [mixed lubrication](/tribology/mixed-lubrication.md)

[^R0471]: Friction and lubrication modelling in sheet metal forming: Influence of lubrication amount, tool roughness and sheet coating on product quality (2017), p. 3, 4
