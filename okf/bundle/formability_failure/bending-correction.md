---
type: Operation
title: bending correction
description: Removing the bending strain added by a small punch radius from measured surface strains to recover membrane stretching limits.
tags: []
sources:
- id: R0446
  resource: /references/R0446.md
  title: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Removing the bending strain added by a small punch radius from measured surface strains to recover membrane stretching limits.

# Key facts

- A sub-size punch increases bending strain on the sheet surface because bending strain rises as the radius of curvature decreases.[^R0446]
- The bending correction was applied by subtracting the calculated bending strain from the measured true surface strains.[^R0446]
- The corrected FLD and FFLD shifted downward by about 4.6% and 3.4% in major strain in plane strain condition.[^R0446]

# Equations

- $e_{bending} = \ln\left(1 + \frac{t_f}{2R_n}\right)$ — Bending strain at the surface; t_f is instantaneous thickness and R_n is radius of curvature of the mid-surface.[^R0446]
- $e_{1,2} = e_{1,2m} - e_{bending}$ — Corrected strain equals measured true surface strain minus bending strain.[^R0446]

# Related concepts

- [limiting dome height test](/testing_characterisation/limiting-dome-height-test.md)
- [fracture forming limit diagram](/formability_failure/fracture-forming-limit-diagram.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0446]: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components (2017), p. 4, 11, 12
