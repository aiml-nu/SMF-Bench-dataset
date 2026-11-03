---
type: Property
title: stress concentration factor
description: The ratio F of matrix stress to defect stress in the model; failure is assumed when the defect stress reaches the critical concentration, and a higher F gives greater formability.
tags: []
sources:
- id: R0296
  resource: /references/R0296.md
  title: Investigation of a stress based failure criterion for sheet metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

The ratio F of matrix stress to defect stress in the model; failure is assumed when the defect stress reaches the critical concentration, and a higher F gives greater formability.

# Key facts

- Increasing F increases the strain based FLC values, meaning the material is more formable.[^R0296]
- F is likely a material property because different materials withstand different stress concentrations before instability; this was not yet measured.[^R0296]
- The shape of the stress and strain FLCs stays relatively consistent as F varies.[^R0296]

# Equations

- $\sigma_A = F \cdot \sigma_B$ — sigma_A is the stress outside the defect, sigma_B the stress inside the defect, and F the stress concentration factor (F less than 1).[^R0296]

# Related concepts

- [stress based forming limit diagram](/formability_failure/stress-based-forming-limit-diagram.md)
- [defect](/formability_failure/defect.md)

[^R0296]: Investigation of a stress based failure criterion for sheet metal (2008), p. 8, 20, 21, 22
