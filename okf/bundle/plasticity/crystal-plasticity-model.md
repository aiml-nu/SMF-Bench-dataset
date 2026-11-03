---
type: Model
title: crystal plasticity model
description: A crystal plasticity model describes slip and twinning on crystal systems with a multiplicative deformation gradient decomposition and a viscoplastic power law for slip rate.
tags: []
sources:
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A crystal plasticity model describes slip and twinning on crystal systems with a multiplicative deformation gradient decomposition and a viscoplastic power law for slip rate.

# Key facts

- The total deformation gradient is decomposed into a lattice stretch-rotation part and a plastic shear part, with the plastic part arising solely from crystallographic slip.[^R0131]
- Slip rate follows a viscoplastic power law in which the rate sensitivity exponent n controls rate dependence; the simulations use n = 50 to make them almost rate independent.[^R0131]
- Twinning is modelled as an additional slip mode with a hardening law that increases stress after saturation, and the reorientation of the lattice by twinning is neglected.[^R0131]

# Equations

- $\dot{\gamma}^{(\alpha)} = \dot{\gamma}_0^{(\alpha)} \left(\frac{\tau^{(\alpha)}}{\tau_Y^{(\alpha)}}\right)^n \mathrm{sign}\left(\frac{\tau^{(\alpha)}}{\tau_Y^{(\alpha)}}\right)$ — Viscoplastic slip rate on system alpha; tau is resolved shear stress, tau_Y the current slip strength, gamma0 a reference strain rate, n the rate sensitivity exponent[^R0131]
- $\tau^{(\alpha)}_Y = \tau_0 + \int_0^t h(\bar{\gamma})\left(\dot{\gamma}^{(\alpha)} + q_{\alpha\beta}\sum_{\alpha\neq\beta}\dot{\gamma}^{(\beta)}\right)d\tau$ — Slip strength evolution with self hardening h and latent hardening coefficients q_ab; tau0 is the initial strength and gamma-bar the accumulated shear over all systems[^R0131]

# Related concepts

- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [slip system](/plasticity/slip-system.md)
- [mechanical twinning](/hardening_microstructure/mechanical-twinning.md)
- [hardening law](/hardening_microstructure/hardening-law.md)

[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 22, 23, 25, 26
