---
type: Model
title: maximum principal stress criterion
description: 'Galileo-Navier criterion: failure when a principal normal stress reaches a limit value; suited to brittle materials, not ductile ones.'
tags: []
sources:
- id: R0038
  resource: /references/R0038.md
  title: Slides on Yield Criteria
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Galileo-Navier criterion: failure when a principal normal stress reaches a limit value; suited to brittle materials, not ductile ones.

# Key facts

- The maximum principal stress criterion states failure occurs when the normal stress reaches a limit value, i.e. the largest principal stress must stay below the tensile limit and the smallest above the negative compressive limit.[^R0038]
- The maximum principal stress criterion is not suitable for ductile materials but is acceptable for brittle materials.[^R0038]
- The Galileo-Navier criterion is not accurate for hydrostatic pressure, because it makes no difference between hydrostatic and simple compression although materials resist hydrostatic pressure much more.[^R0038]
- Bridgman tests at around 25000 atm showed that metals are compressible to a significant extent and that yielding is unaffected by hydrostatic stress, tensile or compressive.[^R0038]

# Equations

- $\lambda_1 < \sigma_L, \quad \lambda_3 > -\sigma_L$ — Principal stress limits: lambda_1 and lambda_3 are the largest and smallest principal stresses and sigma_L is the limit normal stress; lambda_2 is irrelevant.[^R0038]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [fracture](/formability_failure/fracture.md)
- [hydrostatic stress](/plasticity/hydrostatic-stress.md)

[^R0038]: Slides on Yield Criteria (2018), p. 5, 6
