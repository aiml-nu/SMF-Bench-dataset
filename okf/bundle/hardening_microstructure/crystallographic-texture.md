---
type: Phenomenon
title: crystallographic texture
description: Crystallographic texture is the preferred orientation distribution of grains in a polycrystalline metal, the main microstructural cause of its plastic anisotropy and formability.
tags:
- texture
- plastic anisotropy
- orientation distribution
- formability
- sheet metal
- polycrystal
sources:
- id: R0009
  resource: /references/R0009.md
  title: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation
- id: R0044
  resource: /references/R0044.md
  title: 'Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter)'
- id: R0062
  resource: /references/R0062.md
  title: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet
- id: R0065
  resource: /references/R0065.md
  title: Effect of Texture Components on the Lankford Parameters in Ferritic Stainless Steel Sheets
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0106
  resource: /references/R0106.md
  title: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0279
  resource: /references/R0279.md
  title: 'The strain path dependence of plastic deformation response of AA5754: Experiment and modeling'
- id: R0291
  resource: /references/R0291.md
  title: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0413
  resource: /references/R0413.md
  title: Microstructural control of aluminum sheet used in automotive applications
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Crystallographic texture is the preferred orientation distribution of crystallites in a polycrystalline metal, defined as the set of volume fractions of crystallites with each orientation and described by an orientation distribution function (ODF) with three Euler angles [^R0407]. A non-random distribution makes the polycrystal macroscopically anisotropic [^R0407]. It is widely regarded as the dominant microstructural feature controlling plastic anisotropy and formability [^R0407][^R0065].

# Key facts

### Anisotropy and yield behaviour
- Macroscopic mechanical anisotropy of a polycrystal arises from texture, grain morphology and intragranular internal stresses, together with single-crystal anisotropy [^R0407].
- For single-phase materials with near-equiaxed grains, texture is the dominant microstructural feature linked to yield locus shape [^R0407].
- Planar anisotropy causes earing in deep drawing and is directly linked to texture; it should ideally be zero [^R0407].
- A material is considered strongly textured only if about 30 to 40 percent of grains have matching orientations; texture is as important as voids, inclusions and grain boundaries for anisotropy [^R0405].
- Texture contributes to anisotropy of yield stress and R values; in AA5754 normalized yield varied more with orientation than measured yield, due to a grain shape effect [^R0413].
- Changing the initial texture, including through-thickness gradients, had the largest effect on predicted r-value, roughly an order of magnitude more than slip or numerical parameters [^R0062].

### Formability and forming limits
- In aluminium (FCC) alloys, rolling texture components generally reduce biaxial formability, whereas the cube recrystallisation texture can be beneficial [^R0407].
- The cube fibre gives high forming limits due to distortional hardening despite a low r-value [^R0407].
- Cube texture reduces formability in rolled aluminium because it promotes localized necking [^R0405].
- Cube-texture grains with misorientation under 15 degrees produce limit strains far below random texture at equi-biaxial stretching [^R0406].
- Spreading a cube texture about its ideal orientation with VPSC gives a smooth increase of limit strains up to the random-texture case, whereas the FC model gives unrealistically high limits [^R0406].

### Evolution during forming
- Texture development depends on initial texture, amount of strain, forming method and manner of deformation [^R0405].
- In AA1050 SPIF, Cube texture is strong early and decreases with straining, while P {110}<111> becomes dominant at the final stage; reduction of Cube and development of P and Brass textures is linked to improved formability [^R0405].
- During ISF of AA1050, texture evolves differently in three strained regions [^R0405].
- Equal-biaxial stretch produces a strong alpha fibre peaking at Brass, and subsequent uniaxial tension rotates grains toward Dillamore, Copper and Goss [^R0291].
- Texture and strain path changes affect the flow response and latent hardening in AA5754 [^R0279].

### Material-specific observations
- As-received AA5754-O has weak texture, mainly cube and rolling components along the beta fibre [^R0291].
- AA6016 is dominated by cube texture, because cube-oriented recrystallization nuclei are more stable during rolling [^R0062].
- High solute Mg and AlMnFe particle-stimulated nucleation in AA5182 retard a strong cube texture [^R0062].
- Steel sheets: relevant fibres lie in the phi2 = 45 degree section [^R0065].
- In CP-Ti, pre-deformation under combined loading changes basal c-axis orientations and produces new texture components [^R0100]; preferred texture and non-shearable precipitates are cited as causes of kinematic hardening [^R0100].
- Copper yield surface changes are attributed to stress-induced texture development and subgrain formation [^R0100].
- Beta-phase texture changes from rotated cube to Goss during deformation [^R0009].
- Extruded Mg rods have c-axes concentrated in the radial plane, while rolled Mg plates have c-axes aligned with the thickness direction [^R0131].
- Full-constraints Taylor predictions correlate better with measured aluminium properties than relaxed constraint models for strains below about 0.5 [^R0413].

### Effects on stress measurement
- Rolled sheet textures make the sin^2 psi X-ray method difficult and are a cause of non-isostress behaviour in balanced biaxial tension [^R0106].
- Texture and accumulated plastic strain change effective X-ray elastic constants, producing differences between rolling and transverse direction stresses [^R0106].

# Equations
- Orientation density function: $\frac{dV_g/V}{dg} = f(g)$, where $dV_g/V$ is the volume fraction of crystallites with orientation within $dg$, $g=\{\varphi_1,\Phi,\varphi_2\}$ are the Euler angles, and $f(g)$ is the texture function [^R0407].
- Non-textured hcp c-axis distribution: $p=\frac{\sin\theta}{2\pi}$, where $p$ is the probability density and $\theta$ the polar angle of the c-axis [^R0131].

# Practical guidance
- Texture is a key input for predicting r-value and forming limits, so initial texture (including through-thickness gradients) should be characterized in models [^R0062][^R0406].

# Related concepts

- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [r-value](/plasticity/r-value.md)
- [anisotropy](/plasticity/anisotropy.md)
- [yield surface](/plasticity/yield-surface.md)
- [visco-plastic self-consistent model](/process_design_simulation/visco-plastic-self-consistent-model.md)
- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [burgers orientation relationship](/hardening_microstructure/burgers-orientation-relationship.md)
- [kernel average misorientation](/testing_characterisation/kernel-average-misorientation.md)
- [slip rate](/plasticity/slip-rate.md)
- [recrystallization texture](/hardening_microstructure/recrystallization-texture.md)

[^R0009]: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation (2022), p. 5
[^R0062]: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet (2020), p. 3, 4, 16, 18
[^R0065]: Effect of Texture Components on the Lankford Parameters in Ferritic Stainless Steel Sheets (2012), p. 1, 2, 5
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 123, 124, 128, 161, 170
[^R0106]: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal (2007), p. 3, 5, 7
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 100, 101, 102, 103
[^R0279]: The strain path dependence of plastic deformation response of AA5754: Experiment and modeling (2013), p. 1, 3
[^R0291]: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths (2012), p. 2, 10
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 95, 115, 119, 121, 131, 278, 279, 283
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 210, 211
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 59, 60, 67, 69, 95, 270, 271, 272
[^R0413]: Microstructural control of aluminum sheet used in automotive applications (1995), p. 5
