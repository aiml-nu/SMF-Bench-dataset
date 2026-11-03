---
type: Model
title: assembly cost model
description: Relational-database cost model for body-in-white assembly from subassemblies, using part, group and group-method tables.
tags: []
sources:
- id: R0531
  resource: /references/R0531.md
  title: Analysis of aluminum in auto body designs and its strategic implications for the aluminum industry
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Relational-database cost model for body-in-white assembly from subassemblies, using part, group and group-method tables.

# Key facts

- Station time equals total annual production time (production days times shifts per day times hours per shift), minus downtime, at the maximum achievable line rate; it sets how many stations are needed for the production volume.[^R0531]
- The model stores joining method equipment costs, number of laborers, material costs, and process speed per join method.[^R0531]

# Equations

- $N_{st}=\frac{V}{R_{max}\,t_{avail}}$ — Approximate number of stations needed, where V is production volume, R_max maximum line rate, and t_avail available annual production time after downtime (illustrative form derived from the text)[^R0531]

# Related concepts

- [body in white](/economics_sustainability/body-in-white.md)
- [resistance spot welding](/quality_defects/resistance-spot-welding.md)

[^R0531]: Analysis of aluminum in auto body designs and its strategic implications for the aluminum industry (2001), p. 43, 44
