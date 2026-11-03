---
type: Property
title: good-mass flow
description: Mass of acceptable sheet blanks heated per second; it sets the specific energy demand and heating system size.
tags: []
sources:
- id: R0546
  resource: /references/R0546.md
  title: Ecological and Economic Feasibility of Inductive Heating for Sustainable Press Hardening Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Mass of acceptable sheet blanks heated per second; it sets the specific energy demand and heating system size.

# Key facts

- Specific energy demand ranges from 0.35 kWh/kg at 0.5 kg/s to 3.46 kWh/kg at 0.02 kg/s for induction, and from 0.40 to 3.68 kWh/kg for the furnace at the same flows.[^R0546]
- Induction energy demand per plate is modelled as 0.66 times the good-mass flow plus 0.22 kWh; the specific demand is the energy divided by the plate mass.[^R0546]

# Equations

- $E_{tot}=0.66\cdot\dot{m}+0.22$ — Energy demand in kWh of the induction system for one sheet plate as a function of good-mass flow m-dot in kg/s.[^R0546]

# Related concepts

- [utilisation rate](/process_design_simulation/utilisation-rate.md)
- [standby operation](/process_design_simulation/standby-operation.md)
- [induction heating](/rate_temperature/induction-heating.md)

[^R0546]: Ecological and Economic Feasibility of Inductive Heating for Sustainable Press Hardening Processes (2023), p. 7, 8
