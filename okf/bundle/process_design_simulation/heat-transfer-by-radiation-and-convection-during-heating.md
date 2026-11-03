---
type: Model
title: heat transfer by radiation and convection during heating
description: Heat losses from a heated sheet by radiation (Stefan-Boltzmann law) and convection, both scaling with surface area, used in the energy model.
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

Heat losses from a heated sheet by radiation (Stefan-Boltzmann law) and convection, both scaling with surface area, used in the energy model.

# Key facts

- Radiation loss is modelled from emissivity (0.80 for 22MnB5), the Stefan-Boltzmann constant and the fourth power of sheet and ambient temperature; the target temperature is 950 °C and ambient 25 °C.[^R0546]
- Convection loss depends on a temperature-dependent heat transfer coefficient and the temperature difference to ambient.[^R0546]

# Equations

- $\dot{Q}_{l,rad}=2\cdot A\cdot\varepsilon_{22MnB5}\cdot\sigma\cdot(T^4-T_\infty^4)$ — Radiative heat loss rate; A is sheet surface area, epsilon emissivity, sigma Stefan-Boltzmann constant, T sheet temperature, T-infinity ambient temperature.[^R0546]
- $\dot{Q}_{l,conv}=2\cdot A\cdot\alpha(T)\cdot(T-T_\infty)$ — Convective heat loss rate; alpha(T) temperature-dependent heat transfer coefficient, A surface area, T sheet temperature, T-infinity ambient temperature.[^R0546]

# Related concepts

- [induction heating](/rate_temperature/induction-heating.md)
- [energy efficiency factor](/process_design_simulation/energy-efficiency-factor.md)

[^R0546]: Ecological and Economic Feasibility of Inductive Heating for Sustainable Press Hardening Processes (2023), p. 6, 20
