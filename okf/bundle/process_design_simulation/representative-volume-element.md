---
type: Model
title: representative volume element
description: A small statistically representative microstructural volume used as a numerical unit cell to derive effective (homogenised) mechanical response, notably for crystal plasticity and dual-phase steel simulations.
tags:
- rve
- homogenisation
- crystal plasticity
- dual-phase steel
- periodic boundary
- microstructure
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0007
  resource: /references/R0007.md
  title: Some elements of microstructural mechanics
- id: R0016
  resource: /references/R0016.md
  title: Microstructural-informed plasticity with reinforcement learning guided data exploration
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0094
  resource: /references/R0094.md
  title: 'Microstructure-based Description of the Deformation of Metals: Theory and Application'
- id: R0299
  resource: /references/R0299.md
  title: Deep learning predicts path-dependent plasticity
- id: R0301
  resource: /references/R0301.md
  title: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A representative volume element (RVE) is a small volume of a heterogeneous or polycrystalline microstructure whose geometry, phase morphology and crystallographic content are representative enough to yield effective macroscopic properties by numerical homogenisation [^R0007][^R0017][^R0055]. It is typically built from EBSD maps or statistically generated grain structures and meshed for finite element or FFT simulation [^R0003][^R0017][^R0301]. Its size must be large enough to reproduce the overall mechanical properties yet small enough to keep computation affordable [^R0003][^R0055].

# Key facts

### Size and representativeness
- An RVE must be large enough to reproduce overall mechanical properties, and its size and averaging approach are the key modelling choices [^R0003][^R0017].
- RVE size depends on the property studied, the contrast between constituent properties, phase morphology and boundary conditions; with very high contrast an RVE may contain too many heterogeneities to compute [^R0007].
- Heterogeneous materials have random phase distributions, so several microstructure realizations are needed to estimate a property and its dispersion [^R0007].
- In a 200-grain polycrystal cube, tensile curves from strain-based and stress-based boundary conditions differed by about 6%, indicating the cube was not yet a representative volume [^R0007].
- The lower-scale model in upscaling multiscale approaches should satisfy the RVE condition and scale separation criterion [^R0353].

### Dual-phase steel examples
- A 25 by 25 micrometre RVE discretised from EBSD data with 0.49 by 0.49 micrometre cells (2601 cells) matched the EBSD martensite fraction of about 4.4% [^R0003].
- Another DP600 RVE was a 25 by 25 micrometre box with grain distinction angle 0.1 degree, digitized to a 25 by 25 element grid with 41.28 percent martensite [^R0003].
- The simulated region was a 25 by 25 micrometre square discretised into a 51 by 51 element grid [^R0003].
- Martensite elements were identified and their dislocation density set to zero when plotting, to separate ferrite and martensite responses [^R0003].
- For DP steel, a 2D RVE of 25 µm edge length with 0.25 µm mesh size was used; mesh refinement finer than 0.25 µm gave no further change [^R0055].
- A 3D statistically generated DP RVE with 46% martensite (25 µm cube, 0.25 µm elements) took about 240 min on 8 cores, versus about 30 min for the 2D model on 8 cores [^R0055].
- Three-dimensional RVE modelling gave better agreement with flow curves than 2D modelling, at higher computational cost [^R0003].
- DP RVEs with 200 or 400 grains were generated with Neper, using grain size as equivalent sphere diameter; generated martensite fractions had a tolerance of about plus or minus 1.5 percent of the target [^R0017].

### Discretisation effects
- Increasing discretisation (decreasing element size) makes the predicted strain distribution more detailed and the deformation pattern more fragmented [^R0003].
- Average misorientation and dislocation density increase as elements are refined, attributed to increased dispersion of martensite regions and more ferrite-martensite interfaces [^R0003].
- Inhomogeneity increases with finer discretisation but saturates at a critical level, around the 51x51 case, so an efficient element size can be selected [^R0003].

### Boundary conditions and homogenisation
- Periodic boundary conditions are enforced with linear constraint equations so that RVE faces stay straight and deform uniformly [^R0017].
- Periodic boundary conditions are used to impose uniaxial or multiaxial macroscopic loading typical of sheet forming characterisation [^R0055].
- The average deformation applied to an RVE is converted into a periodic boundary value problem, and stresses and plastic energy are homogenised to build a database [^R0299].
- The RVE volume is computed from displacements of a master node on the cube, each side having an initial length of 1 unit [^R0017].
- Macroscopic quantities are obtained by averaging field variables over all grid cells, which keeps the polycrystalline nature of the material [^R0301].

### Applications
- RVE calculations predict the effective stress-strain response of dual-phase steels from their microstructure [^R0017].
- Training data for a yield surface can be generated from RVE simulations or experiments, for example with an FFT solver [^R0016].
- Cold rolling was simulated on statistically reconstructed ferrite-pearlite RVEs with EBSD-based initial texture; predicted hardening agreed well with tensile tests [^R0094].
- In one study, 15,000 deformation paths with 100 states each were simulated on the RVE, taking about 2 weeks on 48 cores [^R0299].
- The RVE workflow used a mesh size of 1.5 micrometres with implicit static ABAQUS runs driven by MATLAB and Python [^R0299].

# Equations
- Volume-averaged stress: $\bar{\sigma}_{ij}=\frac{1}{V}\sum_{k}\sigma_{ij}^{(k)}\,IVOL^{(k)}$ [^R0017], where $\bar{\sigma}_{ij}$ is the averaged stress component, $\sigma_{ij}^{(k)}$ the stress at integration point $k$, $IVOL^{(k)}$ the integration-point volume, and $V$ the current RVE volume.

# Practical guidance
- Select an element size at which inhomogeneity saturates, as refinement beyond it adds cost without changing the trend [^R0003].
- Choose RVE size to be large enough for the physical attributes of the microstructure yet small enough for acceptable computation time [^R0017][^R0055].
- Check convergence of boundary-condition choice, since strain-based and stress-based conditions can give different responses for small cubes [^R0007].

# Related concepts

- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [electron backscatter diffraction](/testing_characterisation/electron-backscatter-diffraction.md)
- [homogenization](/process_design_simulation/homogenization.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [martensite banding](/hardening_microstructure/martensite-banding.md)
- [dislocation density](/hardening_microstructure/dislocation-density.md)
- [deformation heterogeneity](/hardening_microstructure/deformation-heterogeneity.md)
- [ferrite-martensite interface](/hardening_microstructure/ferrite-martensite-interface.md)
- [strain localization](/formability_failure/strain-localization.md)
- [grain discretization size effect](/process_design_simulation/grain-discretization-size-effect.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 4, 5, 12, 32, 33, 57, 66, 124, 127, 134, 137, 139, 244, 245, 250
[^R0007]: Some elements of microstructural mechanics (2003), p. 2, 12, 19
[^R0016]: Microstructural-informed plasticity with reinforcement learning guided data exploration (2021), p. 7
[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 26, 27, 49, 52, 57, 58, 97, 98
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 23, 24
[^R0094]: Microstructure-based Description of the Deformation of Metals: Theory and Application (2011), p. 10
[^R0299]: Deep learning predicts path-dependent plasticity (2019), p. 2, 3, 6
[^R0301]: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks (2025), p. 5, 6
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 13
