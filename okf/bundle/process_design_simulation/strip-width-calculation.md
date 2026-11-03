---
type: Process
title: strip width calculation
description: Blank width is found by dividing the section into straight and curved elements and adding bend-allowance-based arc lengths.
tags: []
sources:
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Blank width is found by dividing the section into straight and curved elements and adding bend-allowance-based arc lengths.

# Key facts

- For blank size calculation, straight element lengths are assumed unchanged during forming, and curved element length is taken along the theoretical neutral axis shifted toward the inside by a bend allowance k, avoiding an overly large starting width.[^R0490]
- For a low carbon annealed steel with bend radius equal to thickness (r:t=1), the k factor is about 0.33.[^R0490]
- The k factor increases in tendency toward 0.5 as the r:t ratio decreases and as yield and tensile strength increase or elongation decreases, with the empirical k giving accurate strip width.[^R0490]

# Equations

- $k = 0.567\frac{R_i/t + 0.25}{1.2 R_i/t + 1}\left(1 + \frac{Y^{2.5}}{250 U^{1.41}}\right)$ — empirical bend allowance k (imperial); R_i inside bend radius in in., t thickness in in., Y yield strength in ksi, U tensile strength in ksi[^R0490]
- $L = 0.0174533(R_i + kt)\alpha$ — strip length of a bent element; L arc length, alpha bend angle in degrees, R_i inside radius, k bend allowance, t thickness[^R0490]

# Related concepts

- [bend allowance](/springback_residual/bend-allowance.md)
- [bend line](/tooling_equipment/bend-line.md)
- [constant arc length forming](/process_design_simulation/constant-arc-length-forming.md)

[^R0490]: Roll Forming Handbook (2005), p. 102, 103, 104
