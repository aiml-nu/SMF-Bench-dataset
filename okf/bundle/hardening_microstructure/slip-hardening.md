---
type: Property
title: slip hardening
description: Evolution of slip resistance g with accumulated shear strain, modelled with isotropic hardening (Taylor-type) and reduced by recovery.
tags: []
sources:
- id: R0013
  resource: /references/R0013.md
  title: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Evolution of slip resistance g with accumulated shear strain, modelled with isotropic hardening (Taylor-type) and reduced by recovery.

# Key facts

- Slip hardening is assumed equal on all slip systems (isotropic hardening), following the Taylor assumption.[^R0013]
- Calibrated 316H parameters were initial hardening modulus h0 = 500 MPa, initial critical resolved shear stress tau0 = 45 MPa and saturation rate exponent m = 0.35.[^R0013]
- The model neglects grain size dependence of slip hardening, which is a recognised limitation.[^R0013]

# Equations

- $\dot{g}_\alpha=h_0\sum_{\beta=1}^{N_s}\left\{\left(1+\frac{h_0\gamma_{sum}}{\tau_0^{m}}\right)^{m-1}|\dot{\gamma}_\beta|\right\}$ — Slip hardening rate with h0 initial hardening modulus, gamma_sum total accumulated shear, tau0 initial CRSS, m saturation exponent, N_s number of slip systems.[^R0013]

# Related concepts

- [recovery](/hardening_microstructure/recovery.md)
- [type III residual stress](/hardening_microstructure/type-iii-residual-stress.md)
- [crystal plasticity finite element model](/process_design_simulation/crystal-plasticity-finite-element-model.md)

[^R0013]: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells (2020), p. 9, 10, 19
