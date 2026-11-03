---
type: Phenomenon
title: plastic strain recovery
description: Time-dependent recovery of plastic strain after nanocrystalline or ultrafine grained samples are loaded beyond yield and unloaded to zero macroscopic stress, driven by residual stresses between small and large grains.
tags:
- plastic strain recovery
- nanocrystalline
- ultrafine grained
- residual stress
- creep
- dislocations
sources:
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plastic strain recovery is the time-dependent recovery of part of the plastic strain after a nanocrystalline or ultrafine grained sample is loaded beyond yield and unloaded to zero macroscopic stress. It is driven by residual stress inhomogeneity arising from grain size and dislocation structures, with residual stresses between small and large grains. [^R0113]

# Key facts

### Magnitude
- Experiments on nanocrystalline aluminium and gold thin films and copper thin films report recovery of plastic strain from about 50% to 100%. [^R0113]
- Bulk nanocrystalline and ultrafine aluminium showed about 30% recovery. [^R0113]
- The amount of recovery varies between experiments, indicating dependence on microstructure, grain size and loading history. [^R0113]

### Mechanisms and dependencies
- At room temperature, atomistic simulations of grains of 10 to 30 nm find plastic strain recovery dominated by dislocation processes. [^R0113]
- After unloading to zero macroscopic stress, part of the plastic strain recovers over time, driven by residual stresses from grain-size-dependent yield stress. [^R0113]
- Strain recovery increases with temperature because thermal activation enhances dislocation motion. [^R0113]
- Strain recovery increases with maximum applied strain because higher dislocation densities create larger residual stresses. [^R0113]

# Equations
- Creep-type evolution of recovered plastic strain: $\dot{\gamma}_r(t)=\dot{\gamma}_0\,\mathrm{sign}(\tau_l(t))\left|\frac{\tau_l(t)}{\mu}\right|^n$, where $\dot{\gamma}_r$ is the recovered shear strain rate, $\dot{\gamma}_0$ is a strain rate constant, $\tau_l$ is the stress in large grains, $\mu$ is the shear modulus and $n$ is the stress exponent. [^R0113]
- Equilibrium of residual stresses after unloading: $(1-v_l)\tau_s(0)+v_l\tau_l(0)=0$, where $v_l$ is the volume fraction of large grains and $\tau_s$ and $\tau_l$ are the residual stresses in small and large grains. [^R0113]

# Practical guidance
- Not addressed in the provided notes.

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [hall-petch effect](/hardening_microstructure/hall-petch-effect.md)
- [grain size effect](/hardening_microstructure/grain-size-effect.md)
- [reverse plastic strain](/hardening_microstructure/reverse-plastic-strain.md)
- [thermally activated dislocation dynamics](/process_design_simulation/thermally-activated-dislocation-dynamics.md)

[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 33, 34, 42, 43, 46
