---
type: Model
title: viscoplastic material
description: Material model in which flow stress depends on equivalent strain rate through a viscosity, used for hot and high-rate forming simulations.
tags: []
sources:
- id: R0577
  resource: /references/R0577.md
  title: 'Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Material model in which flow stress depends on equivalent strain rate through a viscosity, used for hot and high-rate forming simulations.

# Key facts

- A power-law viscosity mu = K(sqrt(3) strain-rate)^(m-1) relates deviatoric stress to strain rate, with energy density proportional to the squared stress divided by the viscosity.[^R0577]
- In the machining example K = K0(1 + a*strain)exp(beta/T) with K0 = 1.25e6 Pa s^m, a = 0.1, beta = 200 K^-1, and rate exponent m = 0.1.[^R0577]

# Equations

- $\mu(\dot{\bar\varepsilon}) = K(\sqrt{3}\dot{\bar\varepsilon})^{m-1}$ — viscosity as function of equivalent strain rate; K consistency, m rate sensitivity index[^R0577]
- $s = 2\mu(\dot{\bar\varepsilon})\dot\varepsilon$ — deviatoric stress from strain rate tensor via viscosity[^R0577]

# Related concepts

- [strain rate](/rate_temperature/strain-rate.md)
- [orthogonal machining](/process_design_simulation/orthogonal-machining.md)
- [error indicator](/process_design_simulation/error-indicator.md)

[^R0577]: Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 12, 17
