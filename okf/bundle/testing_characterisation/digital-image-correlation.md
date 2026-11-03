---
type: Test Method
title: digital image correlation
description: Optical full-field technique that tracks a speckle pattern on a specimen surface between images to measure displacement and strain during forming and mechanical tests.
tags:
- digital image correlation
- full-field strain
- speckle pattern
- optical measurement
- strain measurement
- sheet metal testing
sources:
- id: R0006
  resource: /references/R0006.md
  title: Microstructure Clones
- id: R0052
  resource: /references/R0052.md
  title: 'Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach'
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0072
  resource: /references/R0072.md
  title: 'Supplemental Material: Extraction of Equivalent Stress Versus Equivalent Plastic Strain Curve of Necking Material in Tensile Test Without Assuming Constitutive Model'
- id: R0137
  resource: /references/R0137.md
  title: Deformation Behavior of a Double Soaked Medium Manganese Steel with Varied Martensite Strength
- id: R0278
  resource: /references/R0278.md
  title: Innovative experimental setup for the investigation of material models with regard to strain hardening behavior
- id: R0282
  resource: /references/R0282.md
  title: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change
- id: R0283
  resource: /references/R0283.md
  title: 'Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling'
- id: R0284
  resource: /references/R0284.md
  title: Predicting the effect of strain path on the strain aging behaviour of Ultra-low carbon steel
- id: R0289
  resource: /references/R0289.md
  title: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel
- id: R0290
  resource: /references/R0290.md
  title: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material
- id: R0293
  resource: /references/R0293.md
  title: Determination of Forming Limit Curves - Strain Path and Failure Analysis
- id: R0296
  resource: /references/R0296.md
  title: Investigation of a stress based failure criterion for sheet metal
- id: R0297
  resource: /references/R0297.md
  title: Nonlinear Strain Paths (A/SP 061, Project LM064)
- id: R0298
  resource: /references/R0298.md
  title: Comparison of nonlinear strain path correction models for the FLD characterization
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
- id: R0340
  resource: /references/R0340.md
  title: Plasticity and Deformation Mechanisms of Ultrafine-Grained Ti in Necking Region Revealed by Digital Image Correlation Technique
- id: R0350
  resource: /references/R0350.md
  title: Study of the dynamic Bauschinger effect in Ti6Al4V by torsion experiments
- id: R0386
  resource: /references/R0386.md
  title: Determination of the Wrinkling Limit Curve in Sheet Metal
- id: R0396
  resource: /references/R0396.md
  title: Refinement of a material model for springback after press forming
- id: R0417
  resource: /references/R0417.md
  title: Yield-Point Phenomenon and Plastic Bands in Ferrite–Pearlite Steels
- id: R0433
  resource: /references/R0433.md
  title: Experimental characterization of sheet metal deformation during electro-hydraulic forming
- id: R0439
  resource: /references/R0439.md
  title: Episode 14 - Forming and Hot Stamping - presentations from FAU Erlangen and Imperial College
- id: R0450
  resource: /references/R0450.md
  title: Experimental studies of necking and fracture limits of boron steel sheet under hot stamping conditions
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
- id: R0507
  resource: /references/R0507.md
  title: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria
- id: R0508
  resource: /references/R0508.md
  title: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Digital image correlation (DIC) is a contactless optical method that tracks a stochastic speckle pattern on a specimen surface across images recorded during deformation. It computes full-field displacement and strain, including major and minor surface strains and, with stereo or multi-camera setups, out-of-plane displacement and thickness strain. It is used in forming tests, tensile tests and microstructural in-situ studies.

# Key facts

### Speckle pattern and setup
- Random black and white speckle patterns are applied by spraying matte white paint and then black spots onto a degreased surface [^R0340]
- A white paint pen was used on the unpolished back to form a ductile base, then black speckles were airbrushed [^R0006]
- The pattern used white paint with black droplets no larger than about 25% of the subset size [^R0289]
- Speckles were sprayed as black paint over white matte paint, with two CCD cameras at 10 frames per second [^R0055]
- A white primer with a black stochastic pattern was used to track facets on the top surface, with two cameras viewing through the die opening [^R0278]
- Large out-of-plane deformation (tens of mm) requires optics with large depth of field so the pattern stays in focus [^R0433]
- A three-camera 3D DIC system with 41-pixel facets and 9-pixel grid spacing was used for incremental stamping [^R0289]
- Multi-camera stereo DIC with front and back systems and a double-sided calibration plate allows direct thickness strain without assumptions [^R0550]

### Processing and correlation
- Software correlates grey levels between reference and deformed images to obtain displacements and local strains [^R0340]
- The sum squared difference criterion is commonly used to match subsets between reference and deformed images [^R0550]
- Software compares consecutive images to give displacement, velocity, strain and strain-rate as functions of time at any point [^R0433]
- Vic2D with a 35 pixel subset, 5 pixel step and strain window of 5 data points was used at 6.66 Hz [^R0006]
- VIC-2D with a 9 by 9 pixel subset (248 µm) and 5 pixel step (138 µm) was used on images every 500 ms [^R0417]
- Marciniak tests used a CMOS camera at 500 images/s with 32-pixel subsets and 16-pixel steps [^R0507]
- Nakajima tests used two CCD cameras at 2 images/s with 7-pixel subsets and 14-pixel steps [^R0507]
- Strain profiles were averaged over five equally spaced line slices across the specimen width [^R0508]
- Thickness strain from DIC is noisy for thin sheet, so RANSAC smoothing removes outliers; least squares is sensitive to noise [^R0550]
- Smaller punch radii give larger surface strain gradients, so results are more sensitive to the chosen facet size [^R0055]

### Frame rates
- Strain was measured with a 12 MP GOM DIC system at 1 frame per second [^R0282]
- The forming process was recorded at 30 Hz with the Aramis 3D system [^R0052]
- A 2D ARAMIS system measured strain fields in uniaxial tension at 60 Hz [^R0509]
- Frame rates of 50 fps at 0.02 /s, 250 fps at 0.1 /s and 500 fps at 0.5 /s were used to resolve strain evolution [^R0450]
- For strain rates above about 1 per second at elevated temperature, a faster camera system is needed [^R0439]
- At frame rates of 20 to 4 Hz, DIC was too slow to resolve serrations in alloy 718, so a 100 Hz force signal was used instead [^R0451]

### Accuracy and validation
- DIC thickness strains agreed with ultrasonic measurements to about 1% [^R0289]
- Measurement uncertainty was reported as ±0.0006 strain [^R0282][^R0290]
- Micro-DIC on SEM images gave micro-strain with about 0.1 % strain resolution [^R0290]
- Dome heights and apex thickness strain agreed within a few percent of caliper measurements [^R0433]
- DIC cannot resolve very high strain in the localized region because speckles are destroyed, so local strain at the failure site is underestimated [^R0340]
- A mesh size comparable to the DIC speckle distance may be too coarse to capture severe plastic deformation in the neck [^R0072]
- Strain was measured with a 99-point grid inside the diffuse neck [^R0297]
- Strain homogeneity: the ARAMIS system showed uniform shear strain with edge effects limited to about 3 mm at each side of a 45 by 3 mm area [^R0302]
- In tension, plane strain held in the central about 25 mm, and strain was homogeneous up to 15 % tensile strain with the peak within 5 % of the centre value [^R0302]

### Uses
- Real-time true strain and actual flow stress in the neck were computed, which conventional engineering curves cannot provide [^R0340]
- Strain measured in situ in the SEM combined DIC and EBSD to observe DX54 microstructure during strain path changes [^R0290]
- Macro-DIC gave strains while micro-DIC with EBSD tracked in-situ microstructure [^R0290]
- DIC with XRD linked strain state and retained austenite change [^R0289]
- DIC detects punch lift-off and fold-over, which load data alone cannot reliably indicate [^R0508]
- DIC is a virtual extensometer: a 25.4 mm virtual extensometer was used in 2D tensile tests [^R0137]
- A 4-point virtual extensometer was used for uniaxial tests [^R0297]
- A DIC system was used as a control unit and virtual extensometer for the Bauschinger test [^R0396]
- Young's modulus from unloading in one steel was 204 to 208 GPa using DIC-derived average strain and load [^R0284]
- Local strain-rate fields from DIC identify moving plastic bands, which 2D strain fields alone cannot [^R0417]
- Ti6Al4V torsion: DIC measured maximum shear pre-strain of 23% and 7% in reverse loading, without fracture [^R0350]
- DIC with a load cell measured the axial true stress-strain curve at the minimum neck section of a rectangular bar [^R0072]
- DIC resolves non-uniform strains in real time beyond uniform elongation without an analytical model [^R0297]
- Strain paths recorded by DIC were used to compute equivalent strains along continuous paths [^R0298]
- DIC was used for effective strains during biaxial and plane-strain pre-straining [^R0283]
- The biaxial test gave an almost proportional strain path, while plane-strain tests showed very slight positive minor strains during most of the test [^R0283]
- Maximum strain values from the Aramis system were taken as the failure point, with n = 3 repeats [^R0293]
- DIC-based determination of HER at the onset of edge crack on the outer radius was recommended by several studies [^R0509]
- Analysis followed ISO 12004-2 using GOM Aramis [^R0298][^R0508]
- The DIC step is labour-intensive; an image-based approach replaces it by using stereo camera images directly [^R0052]
- Incorporating DIC with a biaxial device would allow stress and strain to be measured simultaneously [^R0296]

# Equations
- Effective strain from principal true strains with thickness strain from volume constancy: $\varepsilon_{eff}=\left[\frac{2}{3}\left(\varepsilon_x^2+\varepsilon_y^2+\varepsilon_z^2\right)\right]^{1/2}$ with $\varepsilon_x+\varepsilon_y+\varepsilon_z=0$, where $\varepsilon_x,\varepsilon_y,\varepsilon_z$ are principal true strains [^R0282]
- Local strains: $\varepsilon_X = \frac{L-L_0}{L_0}$ and $\varepsilon_Y = \frac{B-B_0}{B_0}$, where $L$ and $B$ are instantaneous gauge length and width and $L_0$, $B_0$ are initial values [^R0340]
- Virtual strain gauge length: $VSGL(mm)=\frac{Resolution(mm/pixel)\times step(pixel)\times filter\ size}{1}$, from camera resolution, correlation step size and filter size [^R0508]

# Practical guidance
- Choose the facet size with care, since smaller punch radii increase sensitivity to facet size [^R0055]
- Check the virtual strain gauge length against a convergence study; a 0.50 mm length was used [^R0508]
- Use a faster camera for high strain rates so enough data points are obtained [^R0439][^R0451]
- Use optics with large depth of field for large out-of-plane deformation [^R0433]
- Use RANSAC smoothing for noisy thickness strain on thin sheet [^R0550]

# Related concepts

- [electron backscatter diffraction](/testing_characterisation/electron-backscatter-diffraction.md)
- [necking](/formability_failure/necking.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [strain rate](/rate_temperature/strain-rate.md)
- [marciniak test](/testing_characterisation/marciniak-test.md)
- [strain path](/formability_failure/strain-path.md)
- [nakajima test](/testing_characterisation/nakazima-test.md)
- [strain localization](/formability_failure/strain-localization.md)
- [microstructure clone](/testing_characterisation/microstructure-clone.md)
- [uniaxial tensile test](/testing_characterisation/uniaxial-tensile-test.md)
- [cross-section method](/formability_failure/cross-section-method.md)

[^R0006]: Microstructure Clones (2025), p. 3
[^R0052]: Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach (2023), p. 3, 4, 15
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 77
[^R0072]: Supplemental Material: Extraction of Equivalent Stress Versus Equivalent Plastic Strain Curve of Necking Material in Tensile Test Without Assuming Constitutive Model (2024), p. 6, 10, 11
[^R0137]: Deformation Behavior of a Double Soaked Medium Manganese Steel with Varied Martensite Strength (2019), p. 3, 4
[^R0278]: Innovative experimental setup for the investigation of material models with regard to strain hardening behavior (2023), p. 4
[^R0282]: Elucidating the deformation behaviour of DX54 steel under a continuous strain path change (2025), p. 4, 16
[^R0283]: Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling (2022), p. 2, 3
[^R0284]: Predicting the effect of strain path on the strain aging behaviour of Ultra-low carbon steel (2022), p. 5
[^R0289]: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel (2018), p. 3, 4, 12
[^R0290]: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material (2024), p. 5, 6, 14
[^R0293]: Determination of Forming Limit Curves - Strain Path and Failure Analysis (2022), p. 5
[^R0296]: Investigation of a stress based failure criterion for sheet metal (2008), p. 68
[^R0297]: Nonlinear Strain Paths (A/SP 061, Project LM064) (2012), p. 7, 22
[^R0298]: Comparison of nonlinear strain path correction models for the FLD characterization (2025), p. 3, 4
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 46, 47, 48
[^R0340]: Plasticity and Deformation Mechanisms of Ultrafine-Grained Ti in Necking Region Revealed by Digital Image Correlation Technique (2021), p. 2, 3, 5
[^R0350]: Study of the dynamic Bauschinger effect in Ti6Al4V by torsion experiments (2012), p. 2, 3
[^R0396]: Refinement of a material model for springback after press forming (2018), p. 4, 7
[^R0417]: Yield-Point Phenomenon and Plastic Bands in Ferrite–Pearlite Steels (2022), p. 3, 4, 7
[^R0433]: Experimental characterization of sheet metal deformation during electro-hydraulic forming (2011), p. 3, 5, 7
[^R0439]: Episode 14 - Forming and Hot Stamping - presentations from FAU Erlangen and Imperial College (2021), p. 3, 4
[^R0450]: Experimental studies of necking and fracture limits of boron steel sheet under hot stamping conditions (2022), p. 11
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 6, 11
[^R0507]: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria (2021), p. 3, 4, 9
[^R0508]: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels (2023), p. 4, 8, 18
[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 2, 6
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 54, 55, 56, 57, 58
