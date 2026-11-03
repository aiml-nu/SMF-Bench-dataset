---
type: Property
title: resolved shear stress
description: Shear stress resolved onto a crystallographic slip system's slip plane and slip direction, which drives dislocation glide and is compared with a critical value to initiate slip.
tags:
- slip
- crystal plasticity
- schmid law
- dislocation glide
- single crystal
- yield
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0094
  resource: /references/R0094.md
  title: 'Microstructure-based Description of the Deformation of Metals: Theory and Application'
- id: R0281
  resource: /references/R0281.md
  title: On the Structure of Stress-Strain Relations for Time-Dependent Plastic Deformation in Metals
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Resolved shear stress is the component of applied stress acting in the slip direction on the slip plane of a slip system. It is the driving quantity for dislocation glide and slip activates when it reaches a critical value. In the continuum crystal plasticity framework it is the stress measure on which slip rate depends.

# Key facts

### Definition and driving role
- Resolved shear stress is the stress component acting in the slip direction within a slip system, causing slip in the plane of the dislocation. [^R0003]
- Slip in a single crystal is driven by the resolved shear stress, the component of tensile stress resolved onto the slip plane and slip direction. [^R0403]
- The shear rate on a slip system depends mainly on the resolved shear stress on that system, often influenced by deformation rates. [^R0094]
- In the conventional continuum assumption (Schmid law), plastic slip on a slip system depends on stress only through the resolved shear stress in the slip direction. [^R0281]

### Critical value and activation
- The critical resolved shear stress is the minimum resolved shear stress that initiates slip in a single crystal; the most favourably oriented slip system yields first. [^R0403]
- Critical resolved shear stress governs the onset of dislocation glide and depends on crystal orientation and loading mode in BCC metals. [^R0003]
- A slip system is activated when its resolved shear stress is adequate, and the resulting density is set by the geometrically necessary dislocation level. [^R0003]

### Yield and hardening
- The yield function is written in terms of the effective resolved shear stress minus the drag stress and hardening. [^R0407]
- Latent hardening and cross effects between slip systems are included in the current state rather than in the stress dependence. [^R0281]
- Yield is reached when the resolved shear stress exceeds the critical value including hardening. [^R0407]

### Rate dependence
- In rate-dependent plasticity the plastic multiplier is a non-negative, monotonically increasing overstress function divided by the relaxation time. [^R0407]

# Equations
- $\tau^{\alpha} = \mathbf{m}^{\alpha}:\boldsymbol{\sigma}$, resolved shear stress on slip system $\alpha$, with Schmid tensor $\mathbf{m}^{\alpha}$ (slip direction and plane normal) contracted with Cauchy stress $\boldsymbol{\sigma}$; general relation, not written in the source text [^R0094]
- $\tau_r=\sigma\cos\psi\cos\lambda$, where $\sigma$ is tensile stress, $\psi$ is the angle between the tensile axis and the slip plane normal, and $\lambda$ is the angle between the tensile axis and the slip direction [^R0403]
- $\tau_{crss}=\sigma_{ys}\,[\cos\psi\cos\lambda]_{max}$, Schmid's law, where $\tau_{crss}$ is the critical resolved shear stress and $\sigma_{ys}$ is the yield strength of the single crystal [^R0403]
- $\Phi^\alpha=\tilde{\tau}^\alpha-[Y^\alpha+\chi^\alpha]$, yield function for slip system $\alpha$, where $\tilde{\tau}^\alpha$ is the effective resolved shear stress, $Y^\alpha$ the drag stress and $\chi^\alpha$ the isotropic hardening [^R0407]
- $\dot{\gamma}^\alpha=\frac{1}{\tau_\alpha}\langle \Phi^\alpha\rangle$, viscoplastic slip rate on slip system $\alpha$ from overstress $\Phi^\alpha$ and relaxation time $\tau_\alpha$, with Macaulay brackets [^R0407]

# Practical guidance
- Slip is initiated on the most favourably oriented slip system first, so the orientation factor $[\cos\psi\cos\lambda]_{max}$ sets the single-crystal yield strength via Schmid's law. [^R0403]

# Related concepts

- [slip system](/plasticity/slip-system.md)
- [schmid law](/plasticity/schmid-s-law.md)
- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [schmid factor](/plasticity/schmid-factor.md)
- [non-schmid effect](/plasticity/non-schmid-effect.md)
- [slip displacement](/plasticity/slip-displacement.md)
- [flow potential](/plasticity/flow-potential.md)
- [plastic deformation gradient multiplicative decomposition](/plasticity/plastic-deformation-gradient-multiplicative-decomposition.md)
- [damage variable](/formability_failure/damage-variable.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 24, 26, 87
[^R0094]: Microstructure-based Description of the Deformation of Metals: Theory and Application (2011), p. 6
[^R0281]: On the Structure of Stress-Strain Relations for Time-Dependent Plastic Deformation in Metals (1970), p. 2, 4
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 34, 35
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 331, 332, 333
