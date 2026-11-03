---
type: Model
title: visco-plastic self-consistent model
description: Visco-plastic self-consistent (VPSC) model predicts polycrystal flow stress and texture evolution by treating each grain as a viscoplastic ellipsoidal inclusion in a self-consistent effective medium.
tags:
- vpsc
- crystal plasticity
- self-consistent model
- texture
- polycrystal
- flow stress
sources:
- id: R0279
  resource: /references/R0279.md
  title: 'The strain path dependence of plastic deformation response of AA5754: Experiment and modeling'
- id: R0282
  resource: /references/R0282.md
  title: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change
- id: R0291
  resource: /references/R0291.md
  title: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The visco-plastic self-consistent (VPSC) model is a polycrystal crystal-plasticity approach that predicts flow stress and texture evolution from single-grain slip behaviour. Each grain is treated as a viscoplastic ellipsoidal inclusion interacting with a homogeneous effective medium made of all grains. Strain compatibility and stress continuity are imposed between each grain and its surroundings.

# Key facts

### Model formulation
- Each grain deforms according to its own directional properties and its stiffness relative to the effective medium [^R0282]
- Each crystal is treated as a plastically deformable ellipsoidal inclusion embedded in an effective medium of all grains; short-range interactions are neglected while long-range interactions are resolved [^R0407]
- VPSC imposes both strain compatibility and stress continuity between grains and their surroundings, unlike Taylor-type models that assume homogeneous strain [^R0407]
- Stress equilibrium and deformation compatibility are satisfied in an average sense [^R0291]

### Slip systems and parameters
- For fcc crystals the model uses 12 slip systems {111}<110>, or 24 when forward and backward slip are counted separately [^R0291]
- The inverse rate sensitivity exponent was set to 20 [^R0291]

### Applications and performance
- VPSC has been widely applied to hcp materials, where plasticity involves both slip and mechanical twinning [^R0407]
- For AA5754, VPSC with 24 FCC slip systems, Voce hardening and calibrated latent hardening strengths reproduced flow stress and texture after 20 % biaxial strain and after 15 % uniaxial strain [^R0279]
- Adding latent hardening, dislocation-solute interactions and static recovery to VPSC successfully predicted the AA5754 flow stress after path change and after static recovery [^R0279]
- After bi-linear straining of AA5754, VPSC gave a qualitatively correct texture prediction but with higher texture intensities than measured [^R0291]

### Simulation settings in a DX54 study
- The tangent linearisation scheme was used, with the initial texture discretised into 16000 orientations from EBSD data [^R0282]
- The out-of-plane stress was set to zero (sigma33 = 0), and the biaxial path was switched on when the major strain reached 0.099 [^R0282]

# Equations
- Single-crystal constitutive law linking grain strain rate $D^g_{ij}$ to grain stress $\sigma^g$: $D^g_{ij}=\sum_{s=1}^{N}\dot{\gamma}_0 m^s_{ij}\left(\frac{\tau^s}{\tau^s_0}\right)^n\left(m^s_{kl}\sigma^g_{kl}\right)^n$, where $N$ is the number of slip systems, $\dot{\gamma}_0$ the reference shear rate, $m^s$ the Schmid tensor, $\tau^s$ the resolved shear stress, $\tau^s_0$ the critical resolved shear stress, and $n$ the rate sensitivity exponent (inverse of rate sensitivity) [^R0282]
- Visco-plastic strain rate per grain: $\dot{\epsilon}_{ij}=\sum_{s=1}^{N}\dot{\gamma}_0\, m^s_{ij}\left(\frac{\tau^s_0}{\tau^s_0}\right)^{n}\left(m^s_{kl}\sigma^g_{kl}\right)$, where $\dot{\gamma}_0$ is the reference shear rate, $m^s$ the Schmid tensor, $\tau^s_0$ the CRSS of slip system $s$, $n$ the inverse rate sensitivity exponent (set to 20), and $\sigma^g$ the grain stress [^R0291]
- Schmid tensor: $m^s_{ij}=\tfrac{1}{2}(b_i n_j+b_j n_i)$, where $b$ is the slip direction and $n$ the slip plane normal [^R0291]

# Practical guidance
- For fcc materials, 12 or 24 slip systems have been used, with the rate sensitivity exponent inverse set to 20 [^R0291]
- Latent hardening, dislocation-solute interactions and static recovery were included to capture path change and recovery effects [^R0279]

# Related concepts

- [latent hardening](/hardening_microstructure/latent-hardening.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [static recovery](/hardening_microstructure/static-recovery.md)
- [dynamic strain aging](/rate_temperature/dynamic-strain-aging.md)
- [slip system](/plasticity/slip-system.md)
- [taylor factor](/plasticity/taylor-factor.md)
- [texture evolution](/hardening_microstructure/texture-evolution.md)
- [Voce hardening law](/hardening_microstructure/voce-law.md)
- [full constraints Taylor model](/hardening_microstructure/full-constraints-taylor-model.md)
- [twinning](/hardening_microstructure/twinning.md)
- [texture](/hardening_microstructure/texture.md)

[^R0279]: The strain path dependence of plastic deformation response of AA5754: Experiment and modeling (2013), p. 3, 4, 5
[^R0282]: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change (2025), p. 2, 7, 8
[^R0291]: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths (2012), p. 5, 8, 10
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 98, 103
