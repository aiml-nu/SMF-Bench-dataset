---
type: Model
title: power-law crystal plasticity model
description: Phenomenological crystal plasticity model where slip rate is a power function of resolved shear stress over critical resolved shear stress with latent hardening; it lacks back-stress and memory terms.
tags: []
sources:
- id: R0301
  resource: /references/R0301.md
  title: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Phenomenological crystal plasticity model where slip rate is a power function of resolved shear stress over critical resolved shear stress with latent hardening; it lacks back-stress and memory terms.

# Key facts

- The PP model fitted to monotonic tension of 304L gives initial critical resolved shear stress 99 MPa, saturation 7295 MPa, initial hardening modulus 445 MPa, reference slip rate 0.001 s^-1, rate sensitivity 20 and hardening parameter 8.0.[^R0301]
- The PP model overpredicts axial ratcheting after about 50 cycles and underpredicts it in the first 40 cycles, because it lacks back-stress and memory terms.[^R0301]

# Equations

- $\dot{\gamma}^\alpha=\dot{\gamma}_0\left|\frac{\tau^\alpha}{\tau_c^\alpha}\right|^n\mathrm{sign}(\tau^\alpha)$ — Slip rate on system alpha; gamma0 is reference slip rate, tau resolved shear stress, tau_c critical resolved shear stress, n rate sensitivity exponent.[^R0301]
- $\dot{\tau}_c^\alpha=\sum_\beta h^{\alpha\beta}|\dot{\gamma}^\beta|$ — Rate of critical resolved shear stress from latent and self hardening; h is hardening modulus between slip systems alpha and beta.[^R0301]
- $h^{\alpha\beta}=q^{\alpha\beta}h^{\alpha\alpha}$ — Latent hardening modulus as scalar multiple q of self-hardening modulus; q equals 1.0 here.[^R0301]
- $h^{\alpha\alpha}=h_0\left(1-\frac{\tau_c}{\tau_s}\right)^a\mathrm{sign}\left(1-\frac{\tau_c}{\tau_s}\right)$ — Self-hardening modulus; h0 initial hardening modulus, tau_s saturation slip resistance, a slip hardening parameter.[^R0301]
- $F=F^eF^p, \quad \dot{F}^p=L^pF^p, \quad L^p=\sum_{\alpha=1}^{n}\dot{\gamma}^\alpha(m^\alpha\otimes n^\alpha)$ — Multiplicative decomposition of deformation gradient into elastic and plastic parts; plastic velocity gradient from slip on 12 FCC slip systems, m and n being slip direction and plane normal.[^R0301]

# Related concepts

- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [slip system](/plasticity/slip-system.md)
- [strain ratcheting](/hardening_microstructure/strain-ratcheting.md)

[^R0301]: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks (2025), p. 3, 4, 6, 8
