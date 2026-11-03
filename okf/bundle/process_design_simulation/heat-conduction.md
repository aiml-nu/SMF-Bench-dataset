---
type: Model
title: heat conduction
description: Heat conduction governs the temperature field in forming and cutting processes, with nonlinear temperature-dependent properties and volumetric heat sources from plastic work.
tags:
- heat conduction
- thermal
- laser cutting
- plastic work
- transient heat
- temperature field
sources:
- id: R0355
  resource: /references/R0355.md
  title: Dynamic Phenomena and Quality Defects in Laser Cutting
- id: R0582
  resource: /references/R0582.md
  title: 'Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Heat conduction describes how temperature fields evolve in sheet metal processes. In laser cutting, the heat conduction equation governs the temperature field and can be solved analytically using averaged thermal properties. In transient deforming bodies, plastic work acts as a volumetric heat source alongside prescribed boundary heat flux.

# Key facts

### Property dependence
- Thermal properties depend on temperature, which makes the heat conduction equation highly nonlinear [^R0355]
- Using average property values introduces only a few percent error and allows analytical solutions without FEM [^R0355]

### Heat sources
- Heat generation from plastic work acts as a volumetric heat source in the transient heat equation [^R0582]

# Equations
- Transient heat equation: $\rho c\frac{dT}{dt}=\mathrm{div}(k\,\mathrm{grad}\,T)+\dot q_v$, where $\rho$ is density, $c$ is heat capacity, $k$ is thermal conductivity, $T$ is temperature, $t$ is time, and $\dot q_v$ is the volumetric heat source [^R0582]

# Related concepts

- [laser cutting](/tooling_equipment/laser-cutting.md)
- [lumped heat capacity matrix](/process_design_simulation/lumped-heat-capacity-matrix.md)
- [time integration of heat equation](/process_design_simulation/time-integration-of-heat-equation.md)

[^R0355]: Dynamic Phenomena and Quality Defects in Laser Cutting (2011), p. 1
[^R0582]: Chapter 4: typical finite elements - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 18
