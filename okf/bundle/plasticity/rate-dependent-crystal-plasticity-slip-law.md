---
type: Equation
title: rate-dependent crystal plasticity slip law
description: Power-law relation giving slip rate on each slip system from resolved shear stress and slip resistance, used in the CP-FEM model.
tags: []
sources:
- id: R0006
  resource: /references/R0006.md
  title: Microstructure Clones
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Power-law relation giving slip rate on each slip system from resolved shear stress and slip resistance, used in the CP-FEM model.

# Key facts

- Slip rate is a power-law function of the ratio of resolved shear stress to slip resistance, with a rate sensitivity exponent m = 0.012 and reference slip rate 1e-5 s^-1 in the clone model.[^R0006]
- The resolved shear stress is obtained from the symmetric Schmid tensor of each slip system and the applied stress; twelve FCC {111}<110> slip systems are used.[^R0006]

# Equations

- $\dot{\gamma}^\alpha=\dot{\gamma}_0\left(\frac{|\tau^\alpha|}{g^\alpha}\right)^{1/m}\operatorname{sign}(\tau^\alpha)$ — Slip rate on slip system alpha; gamma-dot_0 is reference slip rate, tau is resolved shear stress, g is slip resistance, m is rate sensitivity factor.[^R0006]
- $\tau^\alpha=\boldsymbol{\sigma}:\mathbf{P}^\alpha$ — Resolved shear stress on slip system alpha; sigma is applied stress and P-alpha is the symmetric Schmid tensor.[^R0006]
- $\mathbf{P}^\alpha=\tfrac{1}{2}(\mathbf{s}^\alpha\otimes\mathbf{n}^\alpha+\mathbf{n}^\alpha\otimes\mathbf{s}^\alpha)$ — Symmetric Schmid tensor; s is slip direction and n is slip plane normal unit vectors.[^R0006]

# Related concepts

- [crystal plasticity finite element model](/process_design_simulation/crystal-plasticity-finite-element-model.md)
- [slip resistance](/hardening_microstructure/slip-resistance.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [schmid factor](/plasticity/schmid-factor.md)
- [hardening](/hardening_microstructure/hardening.md)

[^R0006]: Microstructure Clones (2025), p. 12, 13
