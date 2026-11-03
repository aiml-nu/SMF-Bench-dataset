---
type: Model
title: mccormick model
description: Phenomenological viscoplastic model of dynamic strain ageing with Arrhenius or power-law flow rule, solute concentration evolution and ageing time relaxation, used for PLC simulation.
tags: []
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Phenomenological viscoplastic model of dynamic strain ageing with Arrhenius or power-law flow rule, solute concentration evolution and ageing time relaxation, used for PLC simulation.

# Key facts

- In McCormick's model the solute concentration near dislocations evolves with the average ageing time of dislocations, and the ageing time relaxes toward the waiting time with a relaxation time equal to that waiting time.[^R0407]
- A power-law flow rule replacing the Arrhenius form avoids the nonphysical finite plastic strain rate that the exponential law gives under elastic unloading.[^R0407]

# Equations

- $\dot{\varepsilon}^p = \dot{\varepsilon}_0 \left\langle \frac{\sigma - R_H(\varepsilon^p)}{S} - H C(t_a) \right\rangle^m$ — power-law flow rule: plastic strain rate from overstress, with characteristic strain rate, material strain-rate exponent m, hardening stress R_H, constants S and H, and solute concentration C[^R0407]
- $C(t_a) = 1 - \exp\left(-\left(\frac{t_a}{t_D}\right)^n\right)$ — solute concentration fraction as a function of ageing time t_a, with t_D diffusion time and n exponent[^R0407]

# Related concepts

- [dynamic strain ageing](/hardening_microstructure/dynamic-strain-ageing.md)
- [orowan equation](/plasticity/orowan-equation.md)
- [portevin-le chatelier effect](/hardening_microstructure/portevin-le-chatelier-effect.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 359, 360, 361
