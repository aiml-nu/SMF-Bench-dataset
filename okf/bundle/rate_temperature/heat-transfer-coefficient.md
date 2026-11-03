---
type: Property
title: heat transfer coefficient
description: Interface heat transfer coefficient between hot blank and forming tool that governs heat flow and cooling during hot stamping and quenching.
tags:
- heat transfer
- hot stamping
- contact pressure
- interface
- quenching
- simulation
sources:
- id: R0431
  resource: /references/R0431.md
  title: A review on hot stamping
- id: R0436
  resource: /references/R0436.md
  title: 'Hot stamping of boron steel sheets with tailored properties: A review'
- id: R0437
  resource: /references/R0437.md
  title: Hot stamping of ultra-high strength steel parts
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
- id: R0502
  resource: /references/R0502.md
  title: 'Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The heat transfer coefficient describes the thermal interaction between a blank and its tool during hot stamping. It governs heat flow from blank to die, cooling rate and resulting hardness. It is a key process characteristic for realistic hot stamping simulation and must generally be identified experimentally [^R0431][^R0436].

# Key facts

### Dependencies
- The coefficient rises with contact pressure because smoothing increases real metal-to-metal contact area [^R0431].
- It rises with contact pressure and reaches a plateau at high pressures because asperities flatten and more metal-to-metal contact occurs [^R0436].
- It depends on contact pressure, blank temperature, scale thickness, roughness and coating thickness [^R0431].
- It decreases significantly with increasing tool temperature [^R0436].
- Heat transfer during quenching depends on the contact condition between part and tool [^R0431].

### Heat flux components
- Heat flux between blank and die combines convection, radiation and conduction terms, each with its own heat transfer coefficient that depends on temperature; the convective coefficient also depends on die pressure [^R0437].
- Contact area size and its change during forming strongly affect the blank temperature drop and therefore the hardness distribution [^R0437].

### Measurement and typical values
- A test rig could apply a maximum contact pressure of 100 MPa during heat transfer identification [^R0436].
- Values were computed from time-temperature data using Newton's cooling law over 500 to 250°C with a specific heat of 607 J/(kg K) [^R0502].
- A mean value of 2000 W/(m2 K) is suggested for coupled thermo-mechanical FE analysis [^R0502].
- Estimated from tool conductivity (30 W/mK at 950 °C) divided by average thickness (132.2 mm punch, 46.6 mm die), giving 227.008 W/m2K for blank-punch and 643.181 W/m2K for blank-die [^R0451]. These estimates are much lower than the 2000 W/(m2 K) suggested in [^R0502], so the sources disagree on magnitude.

# Equations
- Lumped Newton cooling: $T(t) = (T_0 - T_\infty)e^{-h(A/(c_p V \rho))t} + T_\infty$, where $T$ is blank temperature at time $t$, $T_0$ initial temperature, $T_\infty$ environment temperature, $h$ heat transfer coefficient, $A$ contact area, $c_p$ heat capacity, $V$ volume, $\rho$ density [^R0431].
- Heat flux from blank to tool: $q = h_{conv} A (T_1 - T_\infty) + h_{rad} A (T_1^4 - T_2^4) + h_{cond} A (T_2 - T_1)$, where $q$ is heat flux, $A$ contact area, $T_1$ blank temperature, $T_2$ die temperature, $T_\infty$ ambient temperature, and $h_{conv}$, $h_{rad}$, $h_{cond}$ the convection, radiation and conduction coefficients. The source notes the ambient-temperature notation in this equation is ambiguous [^R0437].
- Tool estimate: $h = k_{tool}/t_{avg}$, where $h$ is the heat transfer coefficient, $k_{tool}$ tool thermal conductivity and $t_{avg}$ average tool thickness [^R0451].
- Newton cooling form used to analyse cooling data: $h = \frac{-m c_p}{A}\frac{dT}{dt}\frac{1}{(T-T_\infty)}$, where $m$ is mass, $c_p$ specific heat, $A$ surface area, $T$ temperature, $t$ time [^R0502].

# Practical guidance
- Identify the coefficient experimentally, since exact identification is necessary for reliable prediction of mechanical properties and microstructure after tailored tempering [^R0436].
- Use a realistic, measured value for hot stamping simulation rather than an assumed one [^R0431][^R0436].

# Related concepts

- [cooling rate](/rate_temperature/cooling-rate.md)
- [contact pressure](/tribology/contact-pressure.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [tool surface](/tooling_equipment/tool-surface.md)
- [tailored tempering](/hardening_microstructure/tailored-tempering.md)
- [heated tool tailoring](/hardening_microstructure/heated-tool-tailoring.md)
- [martensite](/hardening_microstructure/martensite.md)
- [hot forming](/plasticity/hot-forming.md)
- [process design simulation](/process_design_simulation/process-design-simulation.md)

[^R0431]: A review on hot stamping (2010), p. 7, 14, 15
[^R0436]: Hot stamping of boron steel sheets with tailored properties: A review (2016), p. 9, 10, 11
[^R0437]: Hot stamping of ultra-high strength steel parts (2017), p. 16
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 10
[^R0502]: Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation (2013), p. 7, 9
