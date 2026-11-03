---
type: Material
title: martensite
description: Hard, brittle transformation phase formed from austenite by rapid quenching, central to the strength of dual-phase and hot-stamped boron steels.
tags:
- martensite
- dual-phase steel
- hot stamping
- boron steel
- quenching
- phase transformation
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0138
  resource: /references/R0138.md
  title: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.)
- id: R0357
  resource: /references/R0357.md
  title: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels
- id: R0431
  resource: /references/R0431.md
  title: A review on hot stamping
- id: R0436
  resource: /references/R0436.md
  title: 'Hot stamping of boron steel sheets with tailored properties: A review'
- id: R0437
  resource: /references/R0437.md
  title: Hot stamping of ultra-high strength steel parts
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Martensite is a hard transformation product formed from austenite when it is rapidly quenched to near room temperature, forming diffusionless transformations [^R0003][^R0437]. In dual-phase steel it appears as closely packed needle-like blocks or islands in the ferrite matrix [^R0003]. Its strength and brittleness largely control the strength of the resulting material [^R0017][^R0436].

# Key facts

### Formation and microstructure
- Martensite forms when austenite is rapidly cooled (quenched) to near room temperature and typically appears as closely packed sharp needles forming blocks or islands in the ferrite matrix [^R0003].
- Martensite forms from austenite by a diffusionless transformation when cooling is fast enough to avoid diffusional phases such as ferrite and bainite [^R0437].
- Martensite grains are much smaller than ferrite grains, so each martensite region may consist of one or a few elements [^R0003].
- Martensitic transformation from austenite is accompanied by volume expansion [^R0357].
- Plastic deformation of austenite accelerates diffusional transformation and suppresses martensite, shifting ferrite and bainite regions left in the CCT diagram [^R0437].

### Mechanical behaviour
- Martensite is much harder than ferrite, so it raises the strength of the ferrite matrix in DP steel but reduces the plastic deformation of the ferrite [^R0003][^R0003].
- Martensite yields after ferrite, and the strength and brittleness of DP steel depend on those of martensite [^R0017].
- Martensite flow behaviour is primarily governed by its carbon content rather than its grain size [^R0017].
- Fully martensitic 22MnB5 and Usibor 1500P produced by fast quenching show mechanical properties that do not vary with cooling rate [^R0436].
- Vickers hardness of boron steel after cooling has a linear dependence on the area fraction of martensite plus bainite [^R0436].
- In fracture tests, fully bainitic microstructure showed greater fracture strain than fully martensitic, and fracture strain dropped going from uniaxial to plane strain [^R0436].
- Full martensite transformation gives very high strength, whereas mixtures of daughter phases give higher ductility [^R0431].
- Increasing martensite volume fraction is an influence on failure occurrence that the forming limit curve does not describe [^R0055].
- Strain localization and stress heterogeneity in DP steel are strongly affected by the geometric arrangement and banding of martensite regions [^R0003].

### Welds and hot stamping
- Martensite in mixed welds causes low ductility and is prone to hydrogen-related defects [^R0138].
- Lean filler Type 308 diluted with ordinary steel can form martensite that embrittles the weld [^R0138].
- A fully martensitic structure in 22MnB5 requires cooling above 27 K/s to complete transformation [^R0436].
- The martensite start temperature Ms is the key parameter for hot stamping simulation and depends on alloy composition [^R0437].
- The flow model for hot stamping should include latent heat, volume change and transformation plasticity until martensite evolution ends [^R0431].
- In the FF980 steel simulation with initial retained austenite volume fraction 0.162, the retained austenite fraction dropped faster on the tension side than on the compression side of a 90 degree V-bend [^R0357].

### Modelling
- In the model martensite is treated with an isotropic yield stress of 1.14 GPa, a yield saturation stress of 3.00 GPa and initial hardening rate of 20 GPa [^R0003].

# Equations
- Isotropic hardening modulus: $h_b=h_0\left(1-\frac{\sigma_c}{S_m}\right)^{a_m}$, where $h_0$ is the initial hardening rate, $\sigma_c$ the current yield stress, $S_m$ the saturation stress and $a_m$ an exponent [^R0003].
- Magee-type martensite volume fraction for carbon steel: $V_m = (1 - V_a - V_p - V_B)\left[1 - \exp\left(-0.011\,(M_s - T)\right)\right]$, where $V_m$ is the martensite fraction, $V_a$, $V_p$, $V_B$ are fractions of other phases, $M_s$ the martensite start temperature in degrees Celsius and $T$ the temperature in degrees Celsius [^R0437].
- Empirical martensite start temperature: $M_s = 550 - 350[C] - 40[Mn] - 35[V] - 20[Cr]$ in degrees Celsius, with bracketed terms as element contents in wt% [^R0437].

# Practical guidance
- Cool boron steel above 27 K/s to obtain a fully martensitic structure [^R0436].
- Mixed welds with lean filler diluted by ordinary steel should be checked for martensite, since it reduces ductility and promotes hydrogen-related defects [^R0138].

# Related concepts

- [cooling rate](/rate_temperature/cooling-rate.md)
- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [ferrite](/hardening_microstructure/ferrite.md)
- [transformation plasticity](/hardening_microstructure/transformation-plasticity.md)
- [hot stamping](/hardening_microstructure/hot-stamping.md)
- [bainite](/hardening_microstructure/bainite.md)
- [austenite](/hardening_microstructure/austenite.md)
- [martensite carbon content](/hardening_microstructure/martensite-carbon-content.md)
- [martensite volume fraction](/hardening_microstructure/martensite-volume-fraction.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [dissimilar metal welding](/quality_defects/dissimilar-metal-welding.md)
- [schaeffler diagram](/hardening_microstructure/schaeffler-diagram.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 5, 28, 45, 48, 61
[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 21, 25
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 5
[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 62
[^R0357]: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels (2023), p. 38, 40
[^R0431]: A review on hot stamping (2010), p. 14, 15
[^R0436]: Hot stamping of boron steel sheets with tailored properties: A review (2016), p. 2, 6, 7, 11
[^R0437]: Hot stamping of ultra-high strength steel parts (2017), p. 17
