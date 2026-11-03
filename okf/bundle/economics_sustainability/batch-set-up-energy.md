---
type: Property
title: batch set-up energy
description: Electrical energy used to heat or prepare dies and machines per batch, amortized over parts made.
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

Electrical energy used to heat or prepare dies and machines per batch, amortized over parts made.

# Key facts

- For SPF, the minimum theoretical die heating energy for cast iron (specific heat 1.28e-4 kWh/kg°C) corresponds only to 18% of the actual batch set-up heating energy, which was 1566 kWh in the case study.[^R0541]

# Equations

- $E_{setup,SPF} = 475 \times (1.28\times10^{-4})^{0.18} \times (M_{die}-M_{machined-away})$ — SPF batch set-up energy in kWh, with 475 °C temperature rise, M_die die mass (kg) and M_machined-away machined mass (kg); the scaling factor 0.18 converts theoretical heating to actual energy[^R0541]

# Related concepts

- [superplastic forming](/process_design_simulation/superplastic-forming.md)
- [stretch forming](/plasticity/stretch-forming.md)
- [die mass](/economics_sustainability/die-mass.md)

[^R0541]: The energy requirements and environmental impacts of sheet metal forming: An analysis of five forming processes (2017), p. 14
