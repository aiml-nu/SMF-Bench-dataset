---
type: Equation
title: slip rate
description: Power-law relation giving the shear strain rate on a slip system from the resolved shear stress, used in crystal plasticity.
tags: []
sources:
- id: R0009
  resource: /references/R0009.md
  title: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Power-law relation giving the shear strain rate on a slip system from the resolved shear stress, used in crystal plasticity.

# Key facts

- The shear strain rate on each slip system depends on the ratio of resolved shear stress to critical resolved shear stress raised to the power n, where n is the inverse of the strain rate sensitivity.[^R0009]
- The polycrystal plastic strain rate is the sum of the slip shear rates weighted by Schmid tensors over all slip systems.[^R0009]

# Equations

- $\dot{\gamma}^s = \dot{\gamma}_0 \left(\frac{|m^s:\sigma|}{\tau_0^s}\right)^n \mathrm{sgn}(m^s:\sigma)$ — Shear strain rate on slip system s; gamma0dot is reference plastic shear rate, m^s Schmid tensor, sigma applied stress, tau0^s critical resolved shear stress, n inverse strain rate sensitivity.[^R0009]
- $\dot{\varepsilon}^p = \sum_{s=1}^{N} m^s \dot{\gamma}^s$ — Plastic strain rate tensor from summing slip contributions over N slip systems; m^s is Schmid tensor and gamma-dot^s the slip rate.[^R0009]

# Related concepts

- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)

[^R0009]: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation (2022), p. 4
