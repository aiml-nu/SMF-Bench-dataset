---
type: Model
title: viscoplastic self-consistent model
description: Polycrystal crystal plasticity model that predicts stress-strain response and texture evolution by treating each grain as an ellipsoidal inclusion in an effective medium.
tags:
- polycrystal plasticity
- vpsc
- texture evolution
- crystal plasticity
- hardening
- self-consistent
sources:
- id: R0282
  resource: /references/R0282.md
  title: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change
- id: R0295
  resource: /references/R0295.md
  title: Hardening behavior and texture evolution of TWIP steel during strain path change
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0409
  resource: /references/R0409.md
  title: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The viscoplastic self-consistent (VPSC) model is a polycrystal crystal plasticity model that links single-crystal slip behaviour to aggregate stress-strain response and texture evolution. Each grain is treated as an ellipsoidal inclusion in an effective medium, so grains can deform differently according to their own orientation and interaction with neighbours, unlike the full-constraint model. The model is built from grain orientations and is used for non-cubic and TWIP metals. [^R0406][^R0282][^R0295]

# Key facts

### Model structure and inputs
- In the self-consistent model each grain deforms according to its own directional properties and its interaction with neighbours, whereas in the full-constraint model local strain equals the macroscopic strain. [^R0406]
- The model uses about 1000 discrete grain orientations weighted by volume fraction. [^R0409]
- The simulation of TWIP steel used 1000 weighted grains extracted from the measured initial texture as model input. [^R0295]
- Viscoplastic rate law: slip rate is related to resolved shear stress through the reference slip rate and the rate sensitivity exponent m. [^R0406]
- A basal-slip-normalised CRSS and strain rate sensitivity m fixed at 0.05 were used. [^R0409]

### Hardening and predictions
- Studies compared isotropic and latent hardening versions of the model. [^R0282]
- With latent hardening, texture evolution during a strain path change was predicted more accurately than with isotropic hardening. [^R0282]
- With the new dislocation hardening law, the model predicted deformation behaviour and texture evolution of TWIP steel in good agreement with experiments. [^R0295]
- The model cannot capture the elasto-plastic transition, so elastic parts of measured curves were removed before comparison. [^R0295]

### Twinning and calibration
- Twinning reorientation was calculated with the predominant twin reorientation scheme; the best results were obtained with affine interaction under full strain-imposed boundary conditions. [^R0295]
- Simulated r-values and textures were fitted to experiments by varying the relative activity of slip modes. [^R0409]
- An inverse approach revealed grain-level CRSS. [^R0409]

# Equations
- $\dot\gamma^s=\dot\gamma_0\,\mathrm{sign}(\tau^s)\left|\frac{\tau^s}{\tau_c^s}\right|^{1/m}$ : viscoplastic slip rate on slip system $s$, where $\dot\gamma_0$ is the reference slip rate, $\tau^s$ the resolved shear stress, $\tau_c^s$ the critical resolved shear stress and $m$ the strain-rate sensitivity exponent. [^R0406]
- $\dot{\mathbf{D}} = \dot{\gamma}\sum_s \mathbf{m}^s \left(\frac{\mathbf{m}^s:\boldsymbol{\sigma}}{\tau^s}\right)^{1/m}$ : rate-sensitive grain deformation rate from Schmid tensors $\mathbf{m}^s$, resolved stress over CRSS, and rate sensitivity $m$. [^R0409]
- $\mathbf{D} = \sum_s \mathbf{m}^s \dot{\gamma}^s$ : grain strain rate as the sum of Schmid tensor times shear rate over slip systems, where $\mathbf{D}$ is the strain rate and $\dot{\gamma}^s$ the slip rate on system $s$. [^R0409]

# Practical guidance
- Remove elastic portions of measured curves before comparing with VPSC predictions, since the model does not capture the elasto-plastic transition. [^R0295]
- For twinning, use the predominant twin reorientation scheme with affine interaction under full strain-imposed boundary conditions, which gave the best results for TWIP steel. [^R0295]
- Use latent hardening rather than isotropic hardening when strain path changes must be predicted for texture. [^R0282]

# Related concepts

- [texture evolution](/hardening_microstructure/texture-evolution.md)
- [texture](/hardening_microstructure/texture.md)
- [latent hardening](/hardening_microstructure/latent-hardening.md)
- [slip system activity](/hardening_microstructure/slip-system-activity.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)
- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)

[^R0282]: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change (2025), p. 16
[^R0295]: Hardening behavior and texture evolution of TWIP steel during strain path change (2015), p. 1, 3, 4
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 195, 196
[^R0409]: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B (2005), p. 5, 9, 10, 11, 18
