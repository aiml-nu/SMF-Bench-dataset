---
type: Phenomenon
title: portevin-le chatelier effect
description: Serrated, discontinuous plastic flow in certain alloys (notably Al-Mg and Cu-Zn) caused mainly by dynamic strain ageing, appearing as stress serrations and deformation bands.
tags:
- plasticity
- dynamic strain ageing
- serrated flow
- al-mg alloys
- cu-zn alloys
- sheet forming
aliases:
- Portevin-Le Chatelier effect
- portevin-lechatelier effect
sources:
- id: R0291
  resource: /references/R0291.md
  title: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths
- id: R0339
  resource: /references/R0339.md
  title: The Effect of Degree of Saturation of Terminal Solid Solutions on Susceptibility to Plastic Instability in Pure Shear
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0416
  resource: /references/R0416.md
  title: 'Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications'
- id: R0438
  resource: /references/R0438.md
  title: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Portevin-Le Chatelier (PLC) effect is an oscillatory, inhomogeneous and discontinuous plastic flow seen in metallic alloys within a certain range of strain, strain rate and temperature[^R0407]. It is usually explained microscopically by dynamic strain ageing, in which moving dislocations interact with each other and with diffusing solute atoms[^R0407]. In Al-Mg alloys it shows up as serrated yielding and deformation bands on sheet surfaces[^R0416][^R0438][^R0291]. Serrated flow in Cu-Zn alloys was reported earlier with a different interpretation of transient instabilities[^R0339].

# Key facts

### Appearance and mechanism
- The PLC effect is seen under load- or displacement-controlled tests[^R0407].
- Serrations arise from an alternation between ageing and breakaway of dislocations, with bands appearing along the gauge length, giving regular serrations on the load-extension curve and surface markings[^R0407].
- Dislocations are pinned and unpinned by impurity clouds[^R0407].
- At room temperature and slow strain rates, Al-Mg alloys show avalanche-type dislocation motion from dislocation pinning by diffusing Mg atoms[^R0416].
- AA5754-O at room temperature shows yield point behaviour and serrated yielding in both RD and TD stress-strain curves[^R0291].

### Dependence on test conditions
- As engineering strain rate decreases, stress-strain curves generally move up, reflecting negative strain-rate sensitivity of flow stress; at 0.1 s^-1 only a first drop occurred with no jerky flow in the cited simulation[^R0407].
- In a soft machine under constant load, the band spreads immediately over the entire gauge length; stress-controlled tests produce a staircase curve with strain bursts[^R0407].
- Macroscopic PLC features depend strongly on the testing machine; constant-strain-rate tests on electronically controlled machines show an initial stress drop and oscillations[^R0407].

### Effects on material
- The PLC effect increases flow stress, ultimate tensile strength and work hardening rate[^R0407].
- It decreases ductility, strain-rate sensitivity coefficient and fracture toughness[^R0407].
- It leaves undesirable surface traces on the final product[^R0407][^R0438].
- Alloys such as certain steels and aluminium alloys, used for car bodies and aircraft fuselages, can show the effect[^R0407].
- Al-Mg alloys produce Luders lines on sheet surfaces, so 5xxx alloys are seldom used as exterior panels[^R0416].

### Cu-Zn alloys
- The strain to onset of serrated flow decreases with increasing zinc content, reaches a minimum near the calculated alpha/alpha-beta phase boundary at room temperature, then increases again[^R0339].
- The total amount of serrated strain is essentially independent of zinc content[^R0339].
- Stepped or serrated load-extension and torque-twist curves appear at onset of transient instability, associated with diffuse strain lines and damped with time, preventing persistent instability[^R0339].
- In torsion each serration gave a brief illumination of a thin band in the plane of pure shear, consistent with transient instability and rapid local heat generation[^R0339].

# Practical guidance
- Cryogenic forming reduces this effect; the reduction is linked to slower solute diffusion at low temperature, which limits Cottrell atmosphere formation[^R0438].

# Related concepts

- [solid solution strengthening](/hardening_microstructure/solid-solution-strengthening.md)
- [plastic instability](/formability_failure/plastic-instability.md)
- [dynamic strain ageing](/hardening_microstructure/dynamic-strain-ageing.md)
- [negative strain-rate sensitivity](/rate_temperature/negative-strain-rate-sensitivity.md)
- [zinc content](/hardening_microstructure/zinc-content.md)
- [phase boundary](/hardening_microstructure/phase-boundary.md)
- [adiabatic shear](/rate_temperature/adiabatic-shear.md)
- [serrated yielding](/rate_temperature/serrated-yielding.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [serrated flow](/formability_failure/serrated-flow.md)
- [strain localization](/formability_failure/strain-localization.md)
- [cryogenic forming](/rate_temperature/cryogenic-forming.md)

[^R0291]: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths (2012), p. 2, 3
[^R0339]: The Effect of Degree of Saturation of Terminal Solid Solutions on Susceptibility to Plastic Instability in Pure Shear (1971), p. 25, 55, 62, 70
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 362, 364, 369, 388, 390, 391
[^R0416]: Superior light metals by texture engineering: Optimized aluminum and magnesium alloys for automotive applications (2013), p. 15
[^R0438]: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components (2018), p. 3, 4
