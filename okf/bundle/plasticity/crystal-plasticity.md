---
type: Model
title: crystal plasticity
description: Crystal plasticity is a grain-level constitutive framework in which plastic deformation arises from slip (and possibly twinning) on crystallographic systems, with orientation-dependent hardening and lattice rotation producing texture evolution.
tags:
- crystal plasticity
- slip systems
- polycrystal
- texture
- schmid law
- homogenization
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0007
  resource: /references/R0007.md
  title: Some elements of microstructural mechanics
- id: R0012
  resource: /references/R0012.md
  title: Experimentally Validated Numerical Framework for Understanding and Predicting Microstructural Effects on Environment-Induced Cracking of Al-Mg Alloys
- id: R0014
  resource: /references/R0014.md
  title: 'Plasticity and Beyond: Microstructures, Crystal-Plasticity and Phase Transitions (CISM course flyer)'
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0018
  resource: /references/R0018.md
  title: Modeling and simulation of microstructure in metallic systems based on multi-physics approaches
- id: R0044
  resource: /references/R0044.md
  title: 'Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter)'
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0062
  resource: /references/R0062.md
  title: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0301
  resource: /references/R0301.md
  title: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0357
  resource: /references/R0357.md
  title: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Crystal plasticity models plastic deformation of individual grains through slip on crystallographic systems, with orientation-dependent hardening and viscoplastic or rate-independent flow rules. Grain responses are aggregated over a polycrystal, through homogenization schemes such as Taylor or self-consistent models, or through full-field finite element representations, to predict the macroscopic response. The framework captures local heterogeneity and texture-driven anisotropy that macroscopic models miss. [^R0017][^R0007][^R0003][^R0014]

# Key facts

### Kinematics and slip
- Plastic strain rate is the symmetric part of the velocity gradient and is accommodated by dislocation slip and/or twinning; the text restricts itself to slip as the only mechanism. [^R0407]
- The grain strain rate is related to slip rates of all slip systems by a sum over systems of Schmid tensors times slip rates. [^R0407]
- Plastic flow results from glide on N slip systems, each defined by a slip plane normal and slip direction. [^R0007]
- Slip starts when the resolved shear stress on a slip system reaches a critical value (Schmid's law). [^R0406]
- In FCC metals plastic slip occurs on 12 slip systems of type {111}<110>. [^R0407][^R0406]
- BCC metals have 48 systems of type {110}<111>, {112}<111> and {123}<111>. [^R0406]
- Rate-independent crystal plasticity requires determining active slip systems; constraint equations can be linearly dependent, so a singular value decomposition with pseudoinverse is used and slip systems with negative slip rate are removed iteratively. [^R0055]
- Relative activity of a deformation mode is its share of the plastic strain increment. [^R0131]

### Hardening and rate effects
- Two hardening variables appear in the viscoplastic model: the isotropic threshold and the kinematic internal stress; kinematic hardening indirectly describes dislocation structure formation under cyclic loading. [^R0007]
- Dislocation interaction matrices account for interactions among slip systems and give improved hardening response. [^R0003]
- Rate sensitivity exponent m is small; a large value of 1/m approaches rate-independent behaviour. [^R0406]
- Rate-dependent formulations following Asaro and Needleman are used for dual-phase steel micromechanical modelling. [^R0017]
- For FCC sheets with twelve {111}<110> systems, hardening parameters used were power-law exponent 0.35, initial hardening rate 390 MPa and initial slip resistance 40 MPa. [^R0055]
- The aluminum model uses a rate-dependent restricted slip power law with saturation-type hardening, considering only the {111}<01-1> family (12 systems). [^R0062]
- Non-Schmid terms: three non-Schmid terms were added to crystal plasticity models to account for tension-compression asymmetry and orientation dependence in BCC metals. [^R0003]

### Polycrystal and scale effects
- Crystal lattice rotation from slip causes texture evolution, the primary component of the micro-scale state. [^R0407]
- Local stresses in a polycrystal differ from macroscopic values because grain orientations differ; favourably oriented (soft) grains yield first and deform more than neighbours. [^R0301]
- Local maximum equivalent plastic strain peaks in the polycrystal RVE are much higher than macroscopic averages for both PP and IK models, while the order of stress paths is unchanged. [^R0301]
- Grain-level parameters identified from polycrystal responses differ from single crystal values due to grain size effects, and identification depends on the homogenization model (e.g. Taylor versus self-consistent). [^R0007]
- An extended Taylor approach with equal velocity gradients in all grains and equal volume fractions gives the macroscopic response; rate-independent polycrystal limit strains were computed with 2000 grains. [^R0055]
- Scale-dependent crystal plasticity is treated with work-conjugate and non-work-conjugate gradient-dependent formulations. [^R0014]
- Plastic behaviour results from interaction of complex substructures on several length scales, so macroscopic response is obtained by averaging over the evolving microstructure. [^R0014]
- In an FE mesh each integration point can represent one grain; each grain can be a single 8-node brick element, and an 8 x 8 x 8 grain RVE with periodic boundary conditions can represent the polycrystal. [^R0407][^R0131]
- Each crystal orientation can be defined with local coordinate systems in ABAQUS, avoiding separate material definitions per orientation. [^R0131]
- Crystal plasticity models are used to calibrate phenomenological yield criteria such as Yld 2000, BBC 2005 and BBC 2008 using virtual laboratory concepts. [^R0353]
- Full-field models including crystal plasticity resolve lower-scale morphology explicitly but are too slow for process optimization or online control. [^R0353]

### Forming and formability
- Advanced models with grain interaction and non-equiaxed grain morphology improve FLC accuracy compared with basic Taylor models. [^R0407]
- Texture strongly affects forming limits: cube texture raises limit strains in the biaxial range, while brass and Goss textures lower them there. [^R0055]
- For hcp Mg alloys, mechanical twinning must be included; the additional twinning hardening can resist localized necking. [^R0407]
- Crystal plasticity was used at room temperature for pure magnesium without strain rate effects. [^R0131]

### Thermal and coupling
- Crystal plasticity models inelastic deformation at mesoscopic length scales and is commonly coupled to phase-field models for chemo-mechanical and twinning problems. [^R0018]
- Plastic dissipation heats the material; the temperature rise couples back through thermal expansion, modified elastic constants and faster dislocation velocity, changing the stress response, which standard simulations often ignore. [^R0018]
- In TWIP steel, including conduction of dissipated plastic heat changes stacking fault energy and thermal expansion and so alters twin volume fraction. [^R0018]
- Crystal plasticity finite element models represent ferrite and martensite grains in dual-phase steel RVEs. [^R0017]
- A crystal plasticity FE model was calibrated using in-situ high energy X-ray diffraction to define slip and transformation parameters for two third generation steels. [^R0357]
- Crystal plasticity models are planned to account for statistically stored and geometrically necessary dislocations, and for hydrogen trapping induced by plastic deformation. [^R0012]
- Plastic deformation of crystals occurs by dislocation gliding and mechanical twinning; some metals show a sharp yield point with strain aging. [^R0044]

# Equations
- Multiplicative decomposition of the deformation gradient: $F = E^e E^p$, where $F$ is the deformation gradient, $E^e$ the elastic part and $E^p$ the plastic part [^R0007]
- Viscoplastic flow rule: $\dot{\gamma}^s = \dot{\gamma}_0 \left|\frac{\tau^s - \chi^s}{K}\right|^n \mathrm{sign}(\tau^s - \chi^s)$, where $\dot{\gamma}^s$ is the slip rate on system s, $\dot{\gamma}_0$ a reference rate, $\tau^s$ resolved shear stress, $\chi^s$ back stress, $K$ drag stress and $n$ rate exponent [^R0007]
- Shear rate on slip system alpha: $\dot{\gamma}^\alpha = \dot{\gamma}_0 (\tau^\alpha/\xi^\alpha)^n \mathrm{sgn}(\tau^\alpha)$, with $\xi^\alpha$ the slip system strength [^R0062]
- Slip system strength evolution: $\dot{\xi}^\alpha = h_0 \sum_{\beta=1}^{N_S} \dot{\gamma}^\beta |1-\xi^\beta/\xi^\infty| \mathrm{sgn}(1-\xi^\beta/\xi^\infty) h^{\alpha\beta}$, where $h_0$ is hardening rate, $N_S$ number of slip systems, $\xi^\infty$ saturation strength and $h^{\alpha\beta}$ interaction matrix [^R0062]
- Local plastic strain rate: $d = \sum_{s=1}^{N} M^{(s)} \dot{\gamma}^{(s)}$, with Schmid tensor $M^{(s)} = \frac{1}{2}(b^{(s)} \otimes m^{(s)} + m^{(s)} \otimes b^{(s)})$, where $b^{(s)}$ is slip direction and $m^{(s)}$ slip plane normal [^R0407]
- Resolved shear stress under uniaxial tension: $\tau^r = \sigma \cos\lambda \cos\phi$, where $\sigma$ is tensile stress, $\lambda$ angle between slip direction and tensile axis, $\phi$ angle between tensile axis and slip plane normal [^R0406]
- Relative activity of mode alpha: $\text{activity} = (\gamma^{(\alpha)}_{j+1}-\gamma^{(\alpha)}_{j-1}) / (\sum_\alpha \gamma^{(\alpha)}_{j+1}-\sum_\alpha \gamma^{(\alpha)}_{j-1})$, where $\gamma^{(\alpha)}$ is accumulated shear strain on the system at increment j [^R0131]

# Practical guidance
- Use local coordinate systems in ABAQUS to define each crystal orientation rather than separate material definitions [^R0131]
- Include mechanical twinning when modelling hcp Mg, since twinning hardening can resist localized necking [^R0407]
- Use singular value decomposition with pseudoinverse for active slip system determination in rate-independent models, removing negative-slip-rate systems iteratively [^R0055]
- Recalibrate grain-level parameters for the homogenization model used, since values differ between Taylor and self-consistent identification [^R0007]

# Related concepts

- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [representative volume element](/process_design_simulation/representative-volume-element.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [texture](/hardening_microstructure/texture.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [latent hardening](/hardening_microstructure/latent-hardening.md)
- [texture evolution](/hardening_microstructure/texture-evolution.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [non-schmid effect](/plasticity/non-schmid-effect.md)
- [lattice curvature](/hardening_microstructure/lattice-curvature.md)
- [crystal elasticity](/plasticity/crystal-elasticity.md)
- [hydrogen trapping](/hardening_microstructure/hydrogen-trapping.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 26, 28, 31
[^R0007]: Some elements of microstructural mechanics (2003), p. 9
[^R0012]: Experimentally Validated Numerical Framework for Understanding and Predicting Microstructural Effects on Environment-Induced Cracking of Al-Mg Alloys (2020), p. 5, 14
[^R0014]: Plasticity and Beyond: Microstructures, Crystal-Plasticity and Phase Transitions (CISM course flyer) (2011), p. 2
[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 96, 97, 98
[^R0018]: Modeling and simulation of microstructure in metallic systems based on multi-physics approaches (2022), p. 1, 8, 9
[^R0044]: Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter) (2000), p. 8
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 58, 59, 60, 61
[^R0062]: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet (2020), p. 5, 6, 7, 8
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 37, 42, 47, 93, 99
[^R0301]: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks (2025), p. 2, 3, 13
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 6, 14
[^R0357]: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels (2023), p. 42
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 188, 189, 195
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 119, 120, 122, 259, 261, 263, 272
