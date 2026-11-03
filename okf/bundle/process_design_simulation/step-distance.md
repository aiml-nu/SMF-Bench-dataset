---
type: Property
title: step distance
description: Spacing between adjacent parts in the strip; it sets die length and scrap, and an error in it was the main source of material cost deviation in one case.
tags: []
sources:
- id: R0544
  resource: /references/R0544.md
  title: An Analytical Cost Estimation Approach for Generic Sheet Metal 3D Models
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Spacing between adjacent parts in the strip; it sets die length and scrap, and an error in it was the main source of material cost deviation in one case.

# Key facts

- Die length grows with the number of stations times blank length plus the step distance between stations.[^R0544]
- Material and scrap cost discrepancies in progressive stamping were attributed to the step distance.[^R0544]

# Equations

- $\text{DieLength} = \text{StationsNumber} \cdot \text{BlankLength} + (\text{StationsNumber} - 1) \cdot \text{StepDistance}$ — Die length in mm; StepDistance is the spacing between neighbouring silhouettes in mm.[^R0544]

# Related concepts

- [progressive stamping](/process_design_simulation/progressive-stamping.md)
- [raw material cost](/economics_sustainability/raw-material-cost.md)

[^R0544]: An Analytical Cost Estimation Approach for Generic Sheet Metal 3D Models (2019), p. 10, 12, 13
