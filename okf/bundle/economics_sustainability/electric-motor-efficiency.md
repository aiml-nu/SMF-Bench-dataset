---
type: Property
title: electric motor efficiency
description: Efficiency of the three-phase induction motors driving hydraulic pumps; losses include stator and rotor copper losses, iron loss, mechanical and stray losses, depending on load factor and control mode.
tags: []
sources:
- id: R0539
  resource: /references/R0539.md
  title: Analytical energy dissipation in large and medium-sized hydraulic press
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Efficiency of the three-phase induction motors driving hydraulic pumps; losses include stator and rotor copper losses, iron loss, mechanical and stray losses, depending on load factor and control mode.

# Key facts

- Active power losses of an asynchronous motor are stator copper loss, iron loss, rotor copper loss, mechanical loss and stray loss, and depend on load factor and motor control mode.[^R0539]
- Motor input electrical energy was measured with a three-phase power analyser using voltage and current, and was about 1011.55 kJ against a calculated 980.86 kJ, a 3.03 percent difference.[^R0539]

# Equations

- $P^{w}_{EM}(\beta,c)=P^{w}_{Fe}+P^{w}_{fw}+P^{w}_{Cu1}+P^{w}_{Cu2}+P^{w}_{stray}$ — Electric-to-mechanical loss as sum of iron, friction-windage, stator copper, rotor copper and stray losses; beta is load factor, c control mode.[^R0539]
- $E=\int_{t_1}^{t_2} u[n]\,i[n]\,dt$ — Measured active electrical energy from sampled voltage u and current i over time; used to verify the calculated input energy.[^R0539]

# Related concepts

- [load and drive mode matching](/economics_sustainability/load-and-drive-mode-matching.md)

[^R0539]: Analytical energy dissipation in large and medium-sized hydraulic press (2015), p. 3, 4, 6
