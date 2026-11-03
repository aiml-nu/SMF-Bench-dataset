---
type: Model
title: slip system hardening
description: Evolution law for the statistically stored dislocation (SSD) density on each slip system, combining mean-free-path multiplication, dipole immobilisation, climb annihilation and cross-slip annihilation.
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

Evolution law for the statistically stored dislocation (SSD) density on each slip system, combining mean-free-path multiplication, dipole immobilisation, climb annihilation and cross-slip annihilation.

# Key facts

- Edge-dislocation density multiplies through a mean-free-path term proportional to the square root of the SSD density and to the shear rate, and is annihilated by climb, which scales with the diffusion coefficient, the SSD density squared and the absolute climb stress.[^R0003]
- Screw dislocations are annihilated by cross-slip with probability proportional to exp(-Qcs/kT) times sinh of an activation-energy term linear in the effective shear stress, so cross-slip removal is stress-dependent and thermally activated.[^R0003]
- The SSD rate on each slip system is symmetrised by dividing by two so that positive and negative slip on the same system are both accounted for, and is coupled through an interaction matrix.[^R0003]
- Passing (long-range) stress is proportional to a constant times shear modulus, Burgers vector and the square root of SSD density, giving a Taylor-type hardening contribution.[^R0003]

# Equations

- $\tau_{pass}=c_1 G b \sqrt{\rho_{SSD}}$ — Passing (long-range) stress from SSD density; c1 a constant, G shear modulus, b Burgers vector magnitude, rho_SSD SSD density.[^R0003]
- $\dot{\rho}_{SSD}=\tfrac{1}{2}\,\mathbf{I}\left(c_4\frac{\sqrt{\rho_{SSD}}}{b}\dot{\gamma}-m_4 D_{eff}\rho_{SSD}^2|\sigma_{climb}|\dot{\gamma}+m_3\frac{\rho_M}{\tau_{eff}}\dot{\gamma}-m_5\sqrt{\rho_{SSD}}P\dot{\gamma}\right)$ — Rate of SSD density change: multiplication by mean free path, climb annihilation, dipole immobilisation of mobile dislocations, and cross-slip annihilation; I is the interaction matrix.[^R0003]

# Related concepts

- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [cross slip](/hardening_microstructure/cross-slip.md)
- [dislocation climb](/hardening_microstructure/dislocation-climb.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 176, 177, 178
