---
type: Property
title: grain size
description: Average crystal grain diameter in a metal, set by cooling rate, annealing and processing history, and controlling strength, ductility, instability and twinning behaviour.
tags:
- grain size
- hall-petch
- annealing
- ductility
- yield strength
- twinning
sources:
- id: R0319
  resource: /references/R0319.md
  title: On the Application of Flow Forming to the Fabrication of Type B Radioactive Material Package Containment Vessels, Rev. 1
- id: R0339
  resource: /references/R0339.md
  title: The Effect of Degree of Saturation of Terminal Solid Solutions on Susceptibility to Plastic Instability in Pure Shear
- id: R0361
  resource: /references/R0361.md
  title: Microstructure and mechanical properties stability of pre-hardening treatment in Al-Cu alloys for pre-hardening forming process
- id: R0370
  resource: /references/R0370.md
  title: Ductility in Metals
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
- id: R0413
  resource: /references/R0413.md
  title: Microstructural control of aluminum sheet used in automotive applications
- id: R0417
  resource: /references/R0417.md
  title: Yield-Point Phenomenon and Plastic Bands in Ferrite–Pearlite Steels
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Grain size is the average diameter (or dimension) of the crystals in a metal. It is set by solidification cooling rate, annealing and thermomechanical history, and it controls strength, ductility, instability onset and twinning behaviour. Its effects are reported in several sources, some of which give differing trends for specific properties.

# Key facts

### Formation and control
- Faster cooling during solidification forms smaller grains, i.e., more grain boundaries [^R0370]
- When a solid is heated, large grains grow at the expense of smaller grains (grain growth), so grain size increases at higher temperatures [^R0370]
- In 5000 series sheet, grain size is set mainly by the extent of cold work and the final anneal, and by dispersoid content [^R0413]
- In 6000 series sheet, grain size after solution treatment is controlled by the precipitate distribution from earlier thermomechanical steps; three routes gave grain sizes of 40.1, 34.4 and 26.5 um [^R0413]
- After annealing, grain size may be non-uniform when different component regions had different amounts of cold work [^R0319]
- Grain size variation should be kept within the material specification range for grain-size-sensitive properties such as creep [^R0319]
- Aging treatment does not significantly affect grain structure or size [^R0361]

### Strength and hardening
- Smaller grains give higher yield strength, following the Hall-Petch relation [^R0485]
- Grain size controls grain boundary strengthening via the Hall-Petch relation [^R0485]
- Ultimate tensile strength decreases with increasing grain size in the single-phase region [^R0339]
- Coarser grains give earlier onset of weak and strong instabilities and lower ultimate tensile strength than fine-grained alloys of the same composition [^R0339]
- Strength of 6000 series alloys is only weakly dependent on grain size over 27-46 um, with the Hall-Petch k term not statistically different from zero [^R0413]
- Material strength, hardness and ductility are affected by grain size [^R0485]

### Ductility, instability and serrated flow
- The larger the grain size, the lower the strain required for the onset of both transient and persistent instability [^R0339]
- Strain to onset of serrated flow increases with grain size in tension [^R0339]
- Checkulin observed that micro-heterogeneity of plastic strain increases with grain size [^R0339]
- Reduction in grain size increased the ductility of copper in dynamic extrusion tests [^R0374]
- Grain size strongly affects twinning, dislocation behaviour and ductility in austenitic and ultrafine steels [^R0374]

### Twinning and deformation mechanism
- Smaller grain size raises the stress for deformation twinning, which has a dependence of inverse square root of grain size [^R0374]
- In materials with grain size above about 1 mm unit dislocations control plasticity; in small grains grain boundary shear becomes the operating mechanism [^R0373]

### Yield drop
- Decreasing grain size favors the yield-drop phenomenon in ferrite-based steels [^R0417]

### Measurement
- Grain size is measured by mean linear intercept on at least 50 grains [^R0373]
- Weighted average grain size uses bins of 200 nm, with grain weight equal to number of grains in bin divided by total grains [^R0373]
- The average grain diameter of a pre-hardened alloy measured by EBSD was 18.79 um [^R0361]

# Equations
- Hall-Petch yield strength: $\sigma_y = \sigma_0 + \frac{k_y}{\sqrt{d_{grain}}}$, where $\sigma_y$ is yield strength, $\sigma_0$ is the stress to start dislocation movement, $k_y$ is the material hardening constant and $d_{grain}$ is the grain size [^R0485]
- Weight of bin i: $w_i = \frac{n_i}{N}$, where $n_i$ is the number of grains in bin i and $N$ is the total number of grains [^R0373]
- Weighted average grain size: $\bar{d}_w = \sum_i d_i w_i$, where $d_i$ is the average size of bin i and $w_i$ its weight [^R0373]

# Practical guidance
- Keep grain size variation within the material specification range for grain-size-sensitive properties such as creep [^R0319]

# Related concepts

- [recrystallization](/hardening_microstructure/recrystallization.md)
- [plastic instability](/formability_failure/plastic-instability.md)
- [deformation twinning](/hardening_microstructure/deformation-twinning.md)
- [grain growth](/hardening_microstructure/grain-growth.md)
- [creep](/rate_temperature/creep.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [solid solution saturation](/hardening_microstructure/solid-solution-saturation.md)
- [precipitation strengthening](/hardening_microstructure/precipitation-strengthening.md)
- [grain boundary](/hardening_microstructure/grain-boundary.md)
- [annealing](/hardening_microstructure/annealing.md)
- [dislocation](/hardening_microstructure/dislocation.md)
- [ultrafine grained structure](/hardening_microstructure/ultrafine-grained-structure.md)

[^R0319]: On the Application of Flow Forming to the Fabrication of Type B Radioactive Material Package Containment Vessels, Rev. 1 (2010), p. 6, 11
[^R0339]: The Effect of Degree of Saturation of Terminal Solid Solutions on Susceptibility to Plastic Instability in Pure Shear (1971), p. 8, 34, 43, 68, 71
[^R0361]: Microstructure and mechanical properties stability of pre-hardening treatment in Al-Cu alloys for pre-hardening forming process (2024), p. 10
[^R0370]: Ductility in Metals (2016), p. 3
[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 42, 67
[^R0374]: High strain rate properties of metals and alloys (2008), p. 15, 17
[^R0413]: Microstructural control of aluminum sheet used in automotive applications (1995), p. 4, 10, 11, 12
[^R0417]: Yield-Point Phenomenon and Plastic Bands in Ferrite–Pearlite Steels (2022), p. 5
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 19
