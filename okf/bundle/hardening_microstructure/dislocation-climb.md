---
type: Phenomenon
title: dislocation climb
description: Diffusion-assisted glide of dislocations out of their slip plane that can annihilate dislocations under normal (climb) stress.
tags: []
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Diffusion-assisted glide of dislocations out of their slip plane that can annihilate dislocations under normal (climb) stress.

# Key facts

- Climb annihilation rate scales with effective diffusion coefficient (bulk diffusion plus core term proportional to SSD density) and with the square of SSD density and the absolute climb stress.[^R0003]
- At high temperature dislocation climb annihilates dislocations; its rate depends on climb stress and effective diffusion rate.[^R0003]
- The effective diffusion coefficient combines volume diffusion and core diffusion, with the core term weighted by dislocation density.[^R0003]

# Equations

- $\dot\rho^{climb}_\alpha=-c_5\frac{D_{eff}b^3\sigma_\alpha}{2k_BT}(\rho_\alpha)^2|\dot\gamma_\alpha|$ — Dislocation annihilation rate by climb; c5 climb distance factor, D_eff effective diffusivity, sigma_alpha climb stress, rho dislocation density[^R0003]

# Related concepts

- [slip system hardening](/hardening_microstructure/slip-system-hardening.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [cross slip](/hardening_microstructure/cross-slip.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 45, 46, 177
