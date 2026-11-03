---
type: Model
title: williams-landel-ferry shift
description: WLF temperature shift function for thermorheologically simple polymers near the glass transition.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

WLF temperature shift function for thermorheologically simple polymers near the glass transition.

# Key facts

- For a thermorheologically simple material, temperature changes are converted to time-scale changes via a shift function alpha_T.[^R0077]
- The WLF shift is only valid over a limited temperature range, typically near the glass transition; it is invalid below T0 minus C2.[^R0077]
- The constants C1 = 17.4 and C2 = 51.6 K are reasonable approximations for many polymers when the reference is the glass transition temperature.[^R0077]

# Equations

- $\log\alpha_T=\frac{-C_1(T-T_0)}{C_2+(T-T_0)}$ — WLF shift factor; C1, C2 material constants, T0 reference temperature, alpha_T(T0)=1.[^R0077]

# Related concepts

- [arrhenius shift](/rate_temperature/arrhenius-shift.md)
- [generalized maxwell model](/rate_temperature/generalized-maxwell-model.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 259, 260
