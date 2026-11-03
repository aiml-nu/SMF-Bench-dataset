---
type: Property
title: power of deformation
description: Power of deformation is the total rate of work dissipated in the strip between two roll stands, used as an objective in roll forming analysis.
tags:
- roll forming
- power of deformation
- energy
- interstand
- strip thickness
sources:
- id: R0491
  resource: /references/R0491.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The power of deformation is the total rate at which work is dissipated in the strip between two roll stands. It is computed by summing plastic and elastic deformation power over all layers, elements and steps in that interstand region [^R0491]. In roll forming simulation it serves as the objective to be minimized, and roll flower design can aim to equalize the deformation work rate across stands [^R0491].

# Key facts

### Definition and calculation
- Total power of deformation is the sum of plastic and elastic deformation power over all layers, elements and steps between two roll stands [^R0491].

### Dependence on strip thickness
- For ERW pipe forming with 4.5 mm thick strip, the calculated power followed W = 4.24 t^2.18 kgf·m/s with t in mm, from guide to stand 1 [^R0491].
- For a fixed tube diameter, the power given to the strip by each profile roll increases with wall thickness roughly as the 2.1 to 2.2 power of thickness [^R0491].

### Dependence on diameter
- With wall thickness fixed, power decreases as diameter increases. Transverse bending strain rises as diameter becomes small and strain hardening raises the power, while the smaller volume at small diameter reduces it; in usual cases the strain and hardening effects dominate [^R0491].

### Optimum parameter (ERW example)
- For ERW pipe forming with 4.5 mm strip, the minimum total power occurred at a parameter n of about 4.4 to 5.0 depending on pass-line, with values near 112 to 114 kgf·m/s [^R0491].

# Equations
- Total power of deformation: $\dot{W}=\sum_k\sum_j\sum_m \Delta V_{k,j,m}\,[(dW^p)_{k,j,m}+(dW^e)_{k,j,m}]$, where $\dot{W}$ is total power, $\Delta V_{k,j,m}$ is the volume of a layer element, and $dW^p$ and $dW^e$ are plastic and elastic power per unit volume [^R0491].
- Thickness scaling for fixed diameter: $\dot{W} \propto t^{2.1\sim2.2}$, where $t$ is wall thickness [^R0491].
- Empirical ERW fit: $W = 4.24\,t^{2.18}$ kgf·m/s, with $t$ in mm [^R0491].

# Related concepts

- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [shape function in roll forming deformation model](/process_design_simulation/shape-function-in-roll-forming-deformation-model.md)
- [energy method](/process_design_simulation/energy-method.md)
- [roll flower](/process_design_simulation/roll-flower.md)
- [edge elongation](/formability_failure/edge-elongation.md)

[^R0491]: Roll Forming Handbook (2005), p. 166, 168, 173, 174
