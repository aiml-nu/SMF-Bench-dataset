---
type: Test Method
title: electron backscatter diffraction
description: Scanning electron microscope technique that maps crystal orientation, phase and grain structure on polished surfaces, used to build microstructure inputs for simulations.
tags:
- ebsd
- orientation mapping
- microstructure
- texture
- crystal plasticity
- sem
aliases:
- electron back-scattered diffraction
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0006
  resource: /references/R0006.md
  title: Microstructure Clones
- id: R0007
  resource: /references/R0007.md
  title: Some elements of microstructural mechanics
- id: R0009
  resource: /references/R0009.md
  title: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation
- id: R0012
  resource: /references/R0012.md
  title: Experimentally Validated Numerical Framework for Understanding and Predicting Microstructural Effects on Environment-Induced Cracking of Al-Mg Alloys
- id: R0062
  resource: /references/R0062.md
  title: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet
- id: R0065
  resource: /references/R0065.md
  title: Effect of Texture Components on the Lankford Parameters in Ferritic Stainless Steel Sheets
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0290
  resource: /references/R0290.md
  title: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material
- id: R0347
  resource: /references/R0347.md
  title: 'Mechanical and microstructural single-crystal Bauschinger effects: Observation of reversible plasticity in copper during bending'
- id: R0356
  resource: /references/R0356.md
  title: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy
- id: R0357
  resource: /references/R0357.md
  title: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Electron backscatter diffraction (EBSD) is an SEM-based crystallographic technique that measures local crystal orientation, phase and grain structure on a microstructure grid. It is used both to characterise texture and misorientation after deformation and to build representative volume elements and meshes for simulations. Its signal comes from only a few tens of nanometres below the surface, so the surface must be highly polished and deformation-free.[^R0100][^R0006][^R0003]

# Key facts

### Measurement and data handling
- EBSD measures crystal orientation, phase, grain size, texture and grain boundary character; in six-dimensional form it gives individual grain orientations from backscatter Kikuchi patterns.[^R0407][^R0357][^R0356][^R0062]
- Pattern quality is a semi-quantitative measure of crystal perfection and an estimate of substructure; it also depends on surface contamination.[^R0407][^R0347]
- Increasing dislocation density at phase boundaries degrades pattern quality and makes indexing harder.[^R0003]
- Ferrite and martensite were separated by pattern quality, because martensite has a more distorted body-centred tetragonal lattice.[^R0357][^R0100]
- Only indexed points are used; non-indexed points are excluded before grain reconstruction.[^R0003]
- Grains are reconstructed by grouping neighbouring points with misorientation below 0.05 degrees; grains smaller than 0.01 micrometre are removed before re-segmentation, and boundaries are then smoothed.[^R0003]
- Boundaries of 2–15° are low-angle and above 15° are high-angle grain boundaries.[^R0356]

### Scan settings reported
- DP600: 15 kV, 14 mm working distance, 100 nm hexagonal grid step, 100 × 100 µm area, about 1.16 million points.[^R0003][^R0012]
- QP980 as-received: 0.1 µm step size.[^R0357]
- Continuous and discontinuous texture tests: 20 keV, 0.5 µm step, about 370 and 270 grains mapped.[^R0290]
- Thin-walled tube scans on the extrusion-radial plane; RD-TD planes at 30 kV with 0.16 µm step over 170 × 120 µm.[^R0100][^R0356]
- Tensile specimen: 100 × 100 µm at 0.25 µm step.[^R0009]
- Sheet alloys AA6016 and AA5182: scans through full thickness at 15 kV, with peak textures of 2.7 MUD (cube) and 1.7 MUD (brass).[^R0062]

### Applications
- In-situ use in SEM chamber during strain path changes of DX54 steel.[^R0290]
- Ex situ scans before and after each loading step of a copper microbeam.[^R0347]
- Pre-deformation scans of grain positions and orientations for crystal plasticity set-up.[^R0006]
- Through-thickness mapping revealed inhomogeneity in hot rolled ferritic stainless steel.[^R0065]
- Grain orientation spread and kernel average misorientation used for ISF of aluminium.[^R0356][^R0405]
- Zinc coating: 2D orientation maps extended to 3D for hexagonal zinc models.[^R0007]

### Limitations
- Grain sampling in one study was too small to be representative, so texture differences may partly reflect local sampling.[^R0290]
- Surface contamination, deformation or oxidation can badly degrade results.[^R0100]

# Equations
- Misorientation threshold for grain grouping: $\theta < 0.05^\circ$, where $\theta$ is the misorientation between neighbouring points.[^R0003]
- Regridding: hexagonal EBSD grid converted to square unit cell of side $0.05\,\mu\text{m}$ over a $25 \times 25\,\mu\text{m}$ region.[^R0003]

# Practical guidance
- Prepare the sample by grinding flat and polishing to an EBSD mirror finish before scanning.[^R0006]
- Choose a step size fine enough to resolve the microstructure, for example 0.1 µm for fine phases or 0.5 µm for grain-level texture.[^R0357][^R0290]
- Use enough grains to be representative; small samples may misrepresent texture.[^R0290]

# Related concepts

- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [representative volume element](/process_design_simulation/representative-volume-element.md)
- [kernel average misorientation](/testing_characterisation/kernel-average-misorientation.md)
- [texture](/hardening_microstructure/texture.md)
- [pole figure](/testing_characterisation/pole-figure.md)
- [texture evolution](/hardening_microstructure/texture-evolution.md)
- [crystal plasticity finite element model](/process_design_simulation/crystal-plasticity-finite-element-model.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [martensite banding](/hardening_microstructure/martensite-banding.md)
- [dual phase steel](/hardening_microstructure/dual-phase-steel.md)
- [microstructure clone](/testing_characterisation/microstructure-clone.md)
- [schmid factor](/plasticity/schmid-factor.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 5, 12, 36, 51, 52, 249, 250, 251
[^R0006]: Microstructure Clones (2025), p. 2, 3
[^R0007]: Some elements of microstructural mechanics (2003), p. 3
[^R0009]: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation (2022), p. 3
[^R0012]: Experimentally Validated Numerical Framework for Understanding and Predicting Microstructural Effects on Environment-Induced Cracking of Al-Mg Alloys (2020), p. 6, 7
[^R0062]: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet (2020), p. 5
[^R0065]: Effect of Texture Components on the Lankford Parameters in Ferritic Stainless Steel Sheets (2012), p. 2, 3
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 89
[^R0290]: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material (2024), p. 6, 8, 9, 10, 14
[^R0347]: Mechanical and microstructural single-crystal Bauschinger effects: Observation of reversible plasticity in copper during bending (2010), p. 2, 3, 8
[^R0356]: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy (2022), p. 3, 4, 9
[^R0357]: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels (2023), p. 5, 6
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 95, 122, 280, 283
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 63, 64
