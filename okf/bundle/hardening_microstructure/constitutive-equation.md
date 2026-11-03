---
type: Model
title: constitutive equation
description: Constitutive equations relate flow stress to strain, strain rate, temperature and microstructure, and are fitted to flow curves for use in forming simulation.
tags:
- constitutive equation
- flow stress
- norton-hoff
- superplasticity
- strain rate sensitivity
- hot forming
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0419
  resource: /references/R0419.md
  title: Mechanical behavior and hardening characteristics of a superplastic Ti-6Al-4V alloy
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Constitutive equations express the flow stress of a material as a function of temperature, effective strain, strain rate and microstructure. They provide the mathematical description of material flow used in forming simulation. For superplastic alloys the description must include grain size evolution. Constants are fitted to experimental flow curves from technological tests.[^R0317][^R0419]

# Key facts

### General form
- The general constitutive equation expresses flow stress as a function of temperature, effective strain, strain rate and microstructure.[^R0317]
- With constant microstructure, it reduces to a function of temperature, strain and strain rate.[^R0317]
- In hot forming, strain hardening is balanced by recovery and recrystallization, so flow stress stays approximately constant with increasing deformation.[^R0317]

### Fitting and parameters
- Constants in the Norton-Hoff (Hensel-Spittel) equation are fitted from experimental flow curves by curve fitting, e.g., by linear regression of the logarithm of the equation.[^R0317]

### Superplastic materials
- A constitutive description for superplastic Ti-6Al-4V at large strains can be built from grain growth kinetics and the basic stress versus strain-rate curve, for arbitrary strain histories.[^R0419]
- Strain-rate sensitivity values taken from plots of constant strain-rate test data have no direct relation to the true strain-rate sensitivity of a material whose microstructure changes during deformation.[^R0419]

# Equations
- Norton-Hoff constitutive equation: $\bar{\sigma} = K \cdot \bar{\varepsilon}^{n} \cdot \dot{\bar{\varepsilon}}^{m} \cdot e^{\beta/T}$, where $\bar{\sigma}$ is flow stress, $\bar{\varepsilon}$ effective strain, $\dot{\bar{\varepsilon}}$ effective strain rate, $K$ strength coefficient, $n$ strain-hardening exponent, $m$ strain-rate sensitivity, $\beta = Q/R$ temperature sensitivity, and $T$ absolute temperature.[^R0317]
- General constitutive form: $\sigma = \sigma_{Y}(T,\bar{\varepsilon},\dot{\bar{\varepsilon}},S)$, where $S$ denotes the microstructure state.[^R0317]

# Practical guidance
- Fit the constants of the Norton-Hoff equation to experimental flow curves, for example by linear regression of the logarithm of the equation.[^R0317]
- For superplastic alloys, do not take strain-rate sensitivity directly from constant strain-rate test plots when microstructure changes during deformation.[^R0419]

# Related concepts

- [flow stress](/plasticity/flow-stress.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [grain growth](/hardening_microstructure/grain-growth.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 128, 129, 130, 134, 136
[^R0419]: Mechanical behavior and hardening characteristics of a superplastic Ti-6Al-4V alloy (1979), p. 8
