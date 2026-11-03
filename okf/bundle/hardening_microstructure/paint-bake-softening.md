---
type: Defect
title: paint bake softening
description: 5000 series sheet softens during the paint bake because Mg-enhanced work hardening stores energy that drives recovery; softening rises with prestrain and time.
tags: []
sources:
- id: R0413
  resource: /references/R0413.md
  title: Microstructural control of aluminum sheet used in automotive applications
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

5000 series sheet softens during the paint bake because Mg-enhanced work hardening stores energy that drives recovery; softening rises with prestrain and time.

# Key facts

- High Mg diffusivity lets dislocations rearrange at elevated temperature, so the high stored energy from work hardening drives recovery and softening during paint bake.[^R0413]
- Softening increases with prestrain and with time at temperature; a simulated 30 min bake at 177 C is used as a benchmark.[^R0413]
- Softening kinetics follow the expression delta sigma = -S ln(1 + t/t0), with S depending on temperature and activation parameters.[^R0413]
- Adding 0.4 wt.% Cu to AA5182 reduces softening during a simulated paint bake by about 50%.[^R0413]

# Equations

- $\Delta\sigma = -S\ln(1 + t/t_0)$ — Change in flow stress from softening versus time t at temperature, with t0 a prestrain-dependent constant and S a temperature/activation constant.[^R0413]

# Related concepts

- [work hardening](/hardening_microstructure/work-hardening.md)
- [solid solution hardening](/hardening_microstructure/solid-solution-hardening.md)
- [precipitation hardening](/hardening_microstructure/precipitation-hardening.md)

[^R0413]: Microstructural control of aluminum sheet used in automotive applications (1995), p. 8
