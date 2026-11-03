---
type: Property
title: coefficient of thermal expansion
description: Material parameter giving the strain (length change) per degree of temperature change, measured relative to a strain-free reference temperature.
tags:
- thermal expansion
- material property
- reference temperature
- thermal strain
- stainless steel
- welding distortion
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0138
  resource: /references/R0138.md
  title: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The coefficient of thermal expansion is a material parameter that relates temperature change to length change, giving thermal strain per degree of temperature change relative to a stress-free reference temperature [^R0077]. It may be isotropic or a tensor for anisotropic materials, with orientation set by the selected coordinate system [^R0077][^R0077]. It can be given as tangent or secant data, and its values depend on the chosen reference temperature [^R0077].

# Key facts

### Definitions and forms
- The secant form is the default in COMSOL and is often used in engineering; its actual values depend on the chosen strain-free reference temperature Tref [^R0077].
- Tangent data must be integrated over temperature to obtain length change, which slows computation if used directly; precomputing the secant coefficient externally is faster [^R0077][^R0077].
- If the measured strain-free temperature differs from the reference temperature, the expansion coefficient must be redefined so the length relation is consistent with the new reference [^R0077].
- Thermal strain equals the coefficient times the difference between current temperature and the strain-free reference temperature [^R0077].
- Anisotropic thermal expansion coefficients are oriented by the selected coordinate system [^R0077][^R0077].

### Austenitic stainless steel versus carbon steel
- Compared with carbon steels, austenitic stainless steels have a slightly lower Young's modulus, higher coefficient of thermal expansion and lower thermal conductivity [^R0138].
- Typical mean CTE from 20 °C to 100 °C is about 16 to 17 x 10^-6 /K for 304 and 316L [^R0138].
- Austenitic stainless steel (19Cr-9Ni) has a mean linear CTE of about 17.6 x 10^-6/K versus 11.7 for carbon steel over the 20 to 628 °C range [^R0138].
- Austenitic stainless has low thermal conductivity, about 28% of carbon steel at 100 °C, which concentrates heat near the weld and increases shrinkage stresses and distortion [^R0138].
- Higher electrical resistivity and lower melting point mean lower welding current is needed than for carbon steel [^R0138].

# Equations
- Tangent form: $\frac{dL}{L}=\alpha_t(T)\,dT$, where $\alpha_t$ is the tangential thermal expansion coefficient, $L$ the length and $T$ the temperature [^R0077].
- Secant form: $\frac{\Delta L}{L_0}=\alpha(T,T_{ref})\,(T-T_{ref})$, where $\Delta L/L_0$ is the relative length change, $\alpha$ the secant coefficient, $T$ the temperature and $T_{ref}$ the reference temperature [^R0077].
- Redefined secant coefficient: $\alpha_r(T)=\frac{\alpha_m(T)+\frac{\alpha_m(T)-\alpha_m(T_{ref})}{T-T_{ref}}\,(T_{ref}-T_m)}{1+\alpha_m(T_{ref})(T_{ref}-T_m)}$, where $\alpha_r$ is the coefficient referenced to $T_{ref}$, $\alpha_m$ the measured coefficient referenced to $T_m$, and $T_m$ the measured strain-free temperature [^R0077].
- Thermal strain: $\varepsilon_{th} = \alpha\,(T - T_{ref})$, where $\alpha$ is the coefficient of thermal expansion, $T$ the temperature and $T_{ref}$ the strain-free reference temperature [^R0077].

# Practical guidance
- Precompute the secant coefficient externally rather than integrating tangent data directly, for faster computation [^R0077].
- Redefine the expansion coefficient when the measured strain-free temperature differs from the reference temperature [^R0077].
- For austenitic stainless steel welds, space tack welds more closely because of the higher CTE, and expect greater distortion and shrinkage stress than with carbon steel [^R0138].

# Related concepts

- [thermal expansion](/rate_temperature/thermal-expansion.md)
- [welding distortion](/quality_defects/welding-distortion.md)
- [temperature dependent material data](/rate_temperature/temperature-dependent-material-data.md)
- [thermal expansion constraint](/process_design_simulation/thermal-expansion-constraint.md)
- [thermal strain](/rate_temperature/thermal-strain.md)
- [thermal conductivity](/rate_temperature/thermal-conductivity.md)
- [residual stress](/springback_residual/residual-stress.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 167, 168, 169, 170, 519, 554, 555, 562, 563
[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 20, 22, 55
