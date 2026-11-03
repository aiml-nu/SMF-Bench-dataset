---
type: Phenomenon
title: tension-compression asymmetry
description: Difference between tensile and compressive flow stress of a metal, which makes yielding depend on the sign of the stress and on the third deviatoric stress invariant.
tags:
- plasticity
- asymmetry
- yield criterion
- twinning
- non-schmid slip
- sd effect
aliases:
- tension compression asymmetry
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0341
  resource: /references/R0341.md
  title: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Tension-compression asymmetry is the difference between the flow stress in uniaxial tension and in uniaxial compression of a metal. It makes yielding depend on the sign of the stress and on the third invariant of the stress deviator. In fully dense metals it is attributed to mechanical twinning or non-Schmid slip at the single-crystal level [^R0341][^R0341].

# Key facts

### Definition and measures
- Asymmetry is quantified by the ratio k: k>0 means higher tensile flow stress, k<0 means higher compressive flow stress, and k=0 is von Mises [^R0341][^R0341].
- The SD effect is the experimentally observed difference between tensile and compressive yield and flow stresses for some metals, and it occurs over a wide range of temperatures and strain rates [^R0043][^R0043].
- The SD effect is observed in many iron-based metals (plain carbon and low alloy steels, cast iron, high-strength steels), and in titanium, aluminum, magnesium, and nickel-based superalloys such as Inconel [^R0043].

### Yield criteria
- The yield function is not even for materials with asymmetry, so the yield locus has no symmetry under (sigma1, sigma2) to (-sigma1, -sigma2) apart from permutation symmetry [^R0341].
- The asymmetry is captured by a yield description (Cazacu et al. 2006) that makes the yield function depend on the third invariant of the stress deviator [^R0341][^R0341].
- Von Mises plasticity cannot capture this asymmetry; a yield function depending only on J2, or an even function of J3, cannot accurately represent an isotropic material exhibiting the SD effect [^R0043][^R0043].
- Von Mises plasticity matched initial yielding in compression of Ti-6Al-4V but could not reproduce later compressive behaviour, giving a force error above 10% [^R0043].

### Material examples
- Ti-6Al-4V shows tension-compression asymmetry, making it suitable for a model with separate tension and compression yield curves [^R0043].
- Low-temperature tests on high-purity niobium and molybdenum single crystals show strong asymmetry, which depends on crystal orientation and on whether the load is tensile or compressive [^R0003].
- Experiments on alpha-iron single crystals show asymmetric flow stress between tension and compression at a range of temperatures; the model reproduced this at MP, SE and ETG scales, with the SE scale giving the closest match [^R0003].
- In dual-phase steel, compression gives stronger strain heterogeneity and hardening than tension because of dislocation interactions and non-Schmid contributions [^R0003].
- Magnesium shows different yielding in tension and compression even in non-textured samples, induced at strains of about 0.05 and 0.10 [^R0131].

### Effects on necking and plastic dissipation
- Materials with k>0 dissipate slightly less energy at necking than von Mises materials, whereas materials with k<0 dissipate significantly more energy [^R0341][^R0341].
- Under plane strain stretching, the material with k<0 undergoes larger plastic dissipation, explaining its larger necking strain and energy dissipated at necking despite a similar necking time [^R0341].
- In the finite element study, the necking strain of the material harder in compression was 13 to 29 percent larger than that of the von Mises material, while the material harder in tension had a necking strain 4 to 10 percent smaller [^R0341].
- The three model materials share elastic behaviour, initial yield stress and hardening in simple tension and differ only in k [^R0341].

### Effects on void growth and damage
- If matrix tensile strength exceeds compressive strength, void growth is faster than predicted by Gurson's criterion [^R0055].
- If matrix tensile strength is lower than compressive strength, void growth is much slower and the zone of maximum porosity shifts from the specimen centre outwards [^R0055][^R0055].
- A tension-compression ratio of about 0.7 to 0.75 for the matrix is enough to produce damage evolution markedly different from a material without strength differential effects [^R0055].
- Damage distribution depends on the absolute value of the strength differential parameter as well as its sign; a difference under 5% in sT/sC (0.75 vs 0.71) produced a strong change in void distribution [^R0055].
- Hexagonal close packed metals are incompressible yet show asymmetry, so classical Gurson models assuming symmetric matrix response are inadequate for them [^R0055].

### Modelling
- Asymmetry in tension and compression yielding was essential for good matches to test data and cannot be modelled in classical von Mises plasticity [^R0043].

# Equations
- SD effect measure: $SD=\frac{\sigma_c-\sigma_t}{\sigma_c+\sigma_t}$, where $\sigma_c$ is the uniaxial compressive yield strength and $\sigma_t$ the uniaxial tensile yield strength; larger absolute SD means stronger asymmetry [^R0043].
- Asymmetry parameter of the Cazacu et al. criterion: $k = \frac{1-\sqrt{\frac{2-(\sigma_T/\sigma_C)^2}{2(\sigma_T/\sigma_C)^2-1}}}{1+\sqrt{\frac{2-(\sigma_T/\sigma_C)^2}{2(\sigma_T/\sigma_C)^2-1}}}$, where $\sigma_T$ is the tensile yield stress and $\sigma_C$ the compressive yield stress; $k=0$ gives von Mises [^R0341].

# Practical guidance
- Use a yield description depending on the third deviatoric stress invariant, or separate tension and compression yield curves, when the material shows asymmetry [^R0341][^R0043].
- Do not rely on classical von Mises or symmetric Gurson models for materials with asymmetry, particularly porous solids and hexagonal close packed metals [^R0043][^R0055].

# Related concepts

- [non-schmid effect](/plasticity/non-schmid-effect.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [bcc metal plasticity](/plasticity/bcc-metal-plasticity.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [generalized yield surface](/plasticity/generalized-yield-surface.md)
- [strength differential](/plasticity/strength-differential.md)
- [yield surface](/plasticity/yield-surface.md)
- [third deviatoric stress invariant](/plasticity/third-deviatoric-stress-invariant.md)
- [twinning](/hardening_microstructure/twinning.md)
- [void growth](/formability_failure/void-growth.md)
- [gurson model](/formability_failure/gurson-model.md)
- [void volume fraction](/formability_failure/void-volume-fraction.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 26, 85, 86, 104, 107
[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 31, 120, 130
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 35, 37, 38
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 93
[^R0341]: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching (2020), p. 4, 5, 6, 24, 36, 37
