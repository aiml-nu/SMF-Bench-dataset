---
type: Phenomenon
title: texture evolution
description: Change in the crystallographic orientation distribution of a polycrystal during plastic deformation, which alters plastic anisotropy, yield locus, r-value and formability.
tags:
- texture
- anisotropy
- lattice rotation
- formability
- deformation texture
- sheet metal
sources:
- id: R0003
  resource: /references/R0003.md
  title: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials
- id: R0282
  resource: /references/R0282.md
  title: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change
- id: R0295
  resource: /references/R0295.md
  title: Hardening behavior and texture evolution of TWIP steel during strain path change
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
Texture evolution is the change of the crystallographic orientation distribution in a polycrystal during plastic deformation. It is driven by grain rotation and slip activity, and it changes the plastic anisotropy of the sheet. Its effect on limit strains depends on the strain path, the homogenization model and the initial texture.[^R0282][^R0003][^R0407][^R0406]

# Key facts

### Effect on anisotropy and formability
- Texture evolution affects the plastic anisotropy r-value, the yield locus and formability of sheet metal.[^R0282]
- Texture evolution also governs formability, anisotropy, surface roughness and corrosion of formed parts.[^R0282]
- For a random initial texture, texture evolution produces greater limit strains in the biaxial zone; for the rolling-type texture S, the FLD without texture updating differs in the biaxial zone.[^R0406]
- Random texture gives higher FLDs than rolling texture S over the range rho > 0 because S develops stronger anisotropy.[^R0406]
- Texture evolution can decrease or increase limit strains depending on the study, so the effect must be analysed through the evolving anisotropy along the strain path.[^R0406]
- Anisotropy evolution had only a minor effect on the final cup profile because the yield locus changed mainly in regions not active during cup drawing.[^R0407]

### Strain path dependence (DX54)
- In DX54 the uniaxial path raised alpha-fiber {114}<110> peak MRD by about 26 % and gamma-fiber {111}<110> peak MRD by about 35 % relative to the initial condition, while biaxial deformation added smaller gains of about 10 % and 16 %.[^R0282]
- Texture increases along the alpha and gamma fibers were less pronounced in the biaxial path (equivalent strain 0.076) than in the uniaxial path (equivalent strain 0.108).[^R0282]
- The uniaxial path produced a larger texture increase than the subsequent biaxial path because it accumulated higher effective strain before the transition (0.108 versus 0.076).[^R0282]
- Incorporating latent hardening in VPSC simulations gave more accurate texture predictions during strain path transition than isotropic hardening, especially in the uniaxial path with higher strain.[^R0282]

### Cup drawing (AA6016-T4)
- Texture evolution developed a Cu component of significant intensity and caused the cube component to remain the most intense feature.[^R0407]
- Texture evolution in cup drawing reduced the overall texture sharpness where the initial mid-plane texture was strong, while a milder texture slightly intensified in some zones.[^R0407]
- Texture index TI is defined as the integral of the squared ODF over orientation space; the mid-plane texture (TI 4.96) was sharper than the through-thickness texture (TI 2.45).[^R0407]

### Initial texture and other observations
- The initial texture of the rolled TWIP sheet is a typical brass-type texture for rolled low stacking fault energy metal.[^R0295]
- The texture effect on strain path change was not evident in this work.[^R0295]
- In DP steels the presence of martensite causes increased misorientation polarization and retexturing of the neighbouring ferrite grains.[^R0003]

### Modelling approach
- Lattice rotation during slip is captured by the misorientation of the elastic deformation gradient rotation relative to the initial orientation, which is how the model tracks texture evolution.[^R0003]
- The method tracks crystal orientation evolution during the simulated plastic process to compute texture under different loading cases.[^R0003]
- Strain-localization and deformation texture prediction is enabled by assigning a distinct orientation to each brick within a grain.[^R0003]

# Equations
- $TI = \int f^2(g)\, dg$, where $TI$ is the texture index, $f(g)$ is the orientation distribution function and $g$ is the orientation over orientation space.[^R0407]

# Practical guidance
- Track the evolving anisotropy along the strain path rather than assuming a fixed texture, since the effect on limit strains can be positive or negative depending on the study.[^R0406]
- Use latent hardening in VPSC-type models when predicting texture during strain path changes.[^R0282]

# Related concepts

- [electron backscatter diffraction](/testing_characterisation/electron-backscatter-diffraction.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)
- [viscoplastic self-consistent model](/process_design_simulation/viscoplastic-self-consistent-model.md)
- [polar decomposition misorientation](/testing_characterisation/polar-decomposition-misorientation.md)
- [gamma fiber texture](/hardening_microstructure/gamma-fiber-texture.md)
- [slip system activity](/hardening_microstructure/slip-system-activity.md)
- [slip system](/plasticity/slip-system.md)
- [visco-plastic self-consistent model](/process_design_simulation/visco-plastic-self-consistent-model.md)
- [taylor factor](/plasticity/taylor-factor.md)
- [strain path change](/hardening_microstructure/strain-path-change.md)
- [pole figure](/testing_characterisation/pole-figure.md)

[^R0003]: Developing a physics-based model within a crystal plasticity finite element framework to analyze texture evolution and deformation heterogeneity in dual-phase steel materials (2023), p. 5, 35, 58, 168, 184
[^R0282]: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change (2025), p. 2, 3, 4, 9, 16
[^R0295]: Hardening behavior and texture evolution of TWIP steel during strain path change (2015), p. 3, 4
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 204, 205, 206
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 114, 115, 120, 121, 123
