---
type: Property
title: marginal energy of forming
description: Fraction of a cycle's energy used to form a part above what the machine would use idling.
tags: []
sources:
- id: R0541
  resource: /references/R0541.md
  title: 'The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Fraction of a cycle's energy used to form a part above what the machine would use idling.

# Key facts

- Marginal energy of forming equals forming energy minus baseload power times forming time, divided by total energy per part.[^R0541]
- Incremental sheet forming had the highest marginal energy fraction of 72% in the case study, while drawing had 11%.[^R0541]

# Equations

- $\eta = \frac{E_{form} - P_{base} \, t_{form}}{E_{part}}$ — eta is marginal energy fraction; E_form forming energy (kWh); P_base baseload power (kW); t_form forming time (h); E_part total energy per part (kWh).[^R0541]

# Related concepts

- [baseload power](/economics_sustainability/baseload-power.md)
- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)

[^R0541]: The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes (2017), p. 11
