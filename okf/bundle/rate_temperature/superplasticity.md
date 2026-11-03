---
type: Phenomenon
title: superplasticity
description: Ability of fine-grained, multiphase metals to undergo very large neck-free tensile elongation at elevated temperature and low strain rate, governed by strain-rate sensitivity.
tags:
- superplasticity
- sheet metal forming
- strain-rate sensitivity
- fine grain
- titanium alloys
- superplastic forming
sources:
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0419
  resource: /references/R0419.md
  title: Mechanical behavior and hardening characteristics of a superplastic Ti-6Al-4V alloy
- id: R0424
  resource: /references/R0424.md
  title: Deformation mechanisms in superplastic AA5083 materials
- id: R0429
  resource: /references/R0429.md
  title: Superplastic Forming 40 Years and Still Growing
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Superplasticity is the ability of fine-grained, multiphase metals to undergo very large, neck-free tensile elongation at elevated temperature and slow strain rate. It is governed mainly by strain-rate sensitivity and by a low rate of damage accumulation. The property is exploited in superplastic forming. [^R0403][^R0424][^R0429]

# Key facts

### Operating conditions
- Superplasticity occurs at T above 0.5 Tm (Tm in K). [^R0403]
- Superplasticity is shown only under appropriate combinations of temperature and strain rate, which must be determined experimentally before forming. [^R0550]
- Ti-6Al-4V with a fine grain size of about 5 to 7 micrometres shows superplastic properties above 900 C. [^R0419]

### Microstructure
- Superplastic materials need a fine grain size (average diameter up to 10 micrometres), equiaxed grains and a multiphase microstructure. [^R0403]
- Superplastic behaviour requires a fine grain structure. [^R0429]
- In Ti-6Al-4V the two-phase alpha-beta mixture retards grain growth and permits a fair degree of superplasticity. [^R0419]
- Fusion welds lose superplasticity in the weld region, while friction stir welds usually show enhanced superplasticity. [^R0429]

### Elongation
- Superplasticity gives tensile elongations approaching 1000% in tension, compared with 30-50% for mild steel. [^R0403]
- Superplasticity gives tensile ductility from a few hundred percent to thousands of percent. [^R0424]
- Measured elongations of superplastic Ti-6Al-4V are somewhat lower than predicted from its strain-rate sensitivity index m. This raises questions about the accuracy of flow data determined at small strains. [^R0419]

### Governing requirements
- Work by Backofen's group at MIT established that strain-rate sensitivity is key to neck-free tensile elongation of superplastic metals. [^R0429]
- The essential condition for superplastic forming is a strain-rate sensitivity index m between 0.4 and 0.9; higher m in this range gives greater elongation. [^R0403]
- Two requirements are a high strain-rate sensitivity to resist flow localization (necking) and a low rate of damage accumulation, such as cavitation. [^R0424]

# Equations
- Strain-rate dependence: $\sigma = C\dot{\varepsilon}^{m}$, where $\sigma$ is true stress, $C$ is a temperature-dependent constant, $\dot{\varepsilon}$ is strain rate, and $m$ is the strain-rate sensitivity index. [^R0403]
- Strain-rate sensitivity index from two stress and strain-rate points: $m=\frac{\log\sigma_2-\log\sigma_1}{\log\dot\varepsilon_2-\log\dot\varepsilon_1}$, where $\sigma_1,\sigma_2$ are stresses and $\dot\varepsilon_1,\dot\varepsilon_2$ are the corresponding strain rates. [^R0403]

# Practical guidance
- Determine the combination of temperature and strain rate experimentally before forming a superplastic Ti alloy. [^R0550]
- Use a fine-grained, equiaxed, multiphase microstructure, and note that fusion welds lose superplasticity in the weld region. [^R0403][^R0429]

# Related concepts

- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [superplastic forming](/process_design_simulation/superplastic-forming.md)
- [cavitation](/quality_defects/cavitation.md)
- [formability](/formability_failure/formability.md)
- [grain size](/hardening_microstructure/grain-size.md)
- [grain growth](/hardening_microstructure/grain-growth.md)
- [constitutive equation](/hardening_microstructure/constitutive-equation.md)
- [necking](/formability_failure/necking.md)

[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 51, 52
[^R0419]: Mechanical behavior and hardening characteristics of a superplastic Ti-6Al-4V alloy (1979), p. 1
[^R0424]: Deformation mechanisms in superplastic AA5083 materials (2005), p. 2
[^R0429]: Superplastic Forming 40 Years and Still Growing (2007), p. 2, 10, 11
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 11
