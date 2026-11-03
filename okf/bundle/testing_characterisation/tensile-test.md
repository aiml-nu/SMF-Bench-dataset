---
type: Test Method
title: tensile test
description: Uniaxial tension test pulls a gripped specimen at controlled rate while recording force and extension, yielding engineering and true stress-strain curves used for yield, strength, ductility, hardening and flow curves.
tags:
- tensile test
- flow curve
- stress-strain
- necking
- r-value
- sheet metal
sources:
- id: R0006
  resource: /references/R0006.md
  title: Microstructure Clones
- id: R0044
  resource: /references/R0044.md
  title: 'Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter)'
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0062
  resource: /references/R0062.md
  title: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet
- id: R0064
  resource: /references/R0064.md
  title: 'Deformation and Fracture Lab Course: Anisotropic and heterogeneous behaviour during plastic deformation'
- id: R0065
  resource: /references/R0065.md
  title: Effect of Texture Components on the Lankford Parameters in Ferritic Stainless Steel Sheets
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0212
  resource: /references/R0212.md
  title: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100)
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0318
  resource: /references/R0318.md
  title: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test
- id: R0339
  resource: /references/R0339.md
  title: The Effect of Degree of Saturation of Terminal Solid Solutions on Susceptibility to Plastic Instability in Pure Shear
- id: R0343
  resource: /references/R0343.md
  title: Necking of an Elastoplastic Metal Bar (Nonlinear Structural Materials Module Application Library)
- id: R0349
  resource: /references/R0349.md
  title: Study of Bauschinger Effect in Various Spring Steels
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
- id: R0367
  resource: /references/R0367.md
  title: Strain Hardening Exponent for 17-4 PH Stainless Steel (BDX-613-577)
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
- id: R0401
  resource: /references/R0401.md
  title: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0417
  resource: /references/R0417.md
  title: Yield-Point Phenomenon and Plastic Bands in Ferrite–Pearlite Steels
- id: R0439
  resource: /references/R0439.md
  title: Episode 14 - Forming and Hot Stamping - presentations from FAU Erlangen and Imperial College
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
- id: R0513
  resource: /references/R0513.md
  title: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
- id: R0556
  resource: /references/R0556.md
  title: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0579
  resource: /references/R0579.md
  title: 'Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The tensile test is a uniaxial test in which a specimen with a reduced gauge section is gripped and pulled at a constant rate while load and extension are recorded [^R0151][^R0412][^R0412]. It produces engineering stress-strain curves from which yield strength, ultimate tensile strength and elongation are read, and it is used to acquire the flow curve of a metal [^R0317][^R0044]. For sheet metal it also gives anisotropy (r values) and elongation data used as formability predictors [^R0064][^R0065].

# Key facts

### Specimen and measurement
- The test piece has shouldered ends gripped in the machine and a reduced parallel gauge section; standard tensile specimens use a 50 mm gauge length and 12.5 mm gauge width, and sheet thickness can vary [^R0412][^R0412].
- Standard test pieces have a parallel reduced section at least four times as long as its width [^R0556].
- Load is measured by a load cell and extension by an extensometer on the gauge length [^R0412][^R0412][^R0556].
- Sheet tests at several in-plane angles: 0, 22.5, 45, 67.5 and 90 degrees to rolling direction with 20 mm width and 80 mm gauge length, five specimens per angle [^R0062][^R0062].
- Width and length strains are measured for r values at 0, 45 and 90 degrees to rolling direction [^R0064][^R0064].
- In uniaxial tension for isotropic material, width and thickness strains are each minus half the axial strain [^R0403][^R0403].

### Curve features and reading
- Strain hardening raises load after yield until maximum load; beyond it deformation localises into diffuse necking and load drops until fracture [^R0412][^R0412][^R0556].
- Plastic deformation is uniform up to maximum load, after which non-uniform extension continues until fracture [^R0556].
- Necking begins at a uniform strain level; afterwards deformation localises in the neck and the specimen fractures shortly after neck initiation [^R0317][^R0317].
- Engineering stress is load divided by initial area, giving a curve independent of specimen size [^R0412].
- For materials without a clear yield point, yield strength is the 0.2 percent offset proof stress [^R0412][^R0349][^R0151].
- Yield strength, UTS, true strain at maximum load and total elongation are read from the engineering curve; for the EDDQ example yield was about 156 MPa, UTS about 294 MPa and total elongation about 45.4 percent [^R0412][^R0412].
- Plotting load against elongation makes the yield limit clearly recognisable [^R0490].
- Elongation and strain hardening are derived from the load-extension curve for sheet [^R0572][^R0572].
- Standard tensile test gives only uniaxial behaviour and reaches true strains of roughly 0.3 before necking; it is simple and inexpensive [^R0318].
- Within the neck, stress and strain are non-uniform, so deriving an optimum flow curve requires care, for example with FEM stress and strain plots across the neck [^R0317][^R0412].
- Fracture strain or elongation at fracture indicates workability [^R0317].
- Ultimate elongation A80 was a better predictor of FLC strains than uniform elongation Ag, because the FLC is taken at the last image before fracture [^R0055][^R0055].

### Strain conventions
- True strain is preferred because true strain values can be added while nominal values cannot [^R0317].
- Engineering strain is converted to true strain as ln(1+e) [^R0412][^R0339][^R0550].
- Constant volume gives A0 l0 = A l, so instantaneous area is derived from current length [^R0339].
- Percent elongation is the change in gauge length over original gauge length times 100 [^R0403][^R0412].

### Hardening and parameters
- Strain hardening exponent n of tempered spring steels at HRc 48 was 0.15 (5160H), 0.21 (9259V) and 0.18 (Duraspring); most metals have n between 0.1 and 0.5 [^R0349].
- Total elongation increases almost linearly with n at small m and faster at higher m, showing strong n-m interaction [^R0579].
- Tensile tests at 500 to 850 degrees C on 22MnB5 showed a strong temperature effect on work hardening, needed for hot forming simulation [^R0439].
- Tests on S960 and S1100 from room temperature to 900 C showed decreased strength and increased ductility at elevated temperature, with S1100 retaining better high-temperature properties [^R0212][^R0212][^R0212].

### Test conditions reported
- Quasi-static strain rates were used, e.g. 1e-4 1/s to 3% strain with unload and reload at 2% for unloading modulus [^R0006].
- Crosshead speeds reported include 0.04 inch/min [^R0367], 0.5 cm/min [^R0339], 20 mm/min [^R0401], 0.01 mm/s [^R0417], 0.025 mm/s at 0.001 1/s strain rate [^R0513], and 10 mm/s for AA 6082 [^R0317].
- Strain rate in the 508 LAS tests was 0.1%/s, with one test at 0.01%/s; strain rate had no significant effect on the curves [^R0364][^R0364].
- The high-temperature extensometer limit of 2% meant strain beyond 2% was extrapolated [^R0364].
- Three samples per material gave average true stress-strain curves [^R0513]; five tensile tests were run on 508 LAS specimens [^R0364].
- Sheet tests were strained 15% at 5e-4 1/s for R values [^R0065].

### Specimen geometry and rate effects (simulation)
- Geometric taper above about 5 percent causes strain concentration at the centre and raises UTS; engineering strain at fracture fell from 0.555 at 0 percent taper to 0.116 at 50 percent (isothermal) [^R0579].
- 2D FEM predicts about 10 percent higher failure strain than 1D at m = 0 because biaxial tension stabilises the neck [^R0579].
- Inertia enhances total elongation only above a critical velocity; below about 2.5 m/s the result matches quasi-static simulation [^R0579][^R0579]. The inertial effect scales as rho_n V^(2-m) = constant [^R0579].
- Thermal gradients under adiabatic conditions reduced ductility by a nearly constant 15.5 percent regardless of initial defect size [^R0579].
- Pearlite suppresses discontinuous yielding at quasi-static rates; at dynamic rates it was reported to have a similar effect [^R0417].

### Sheet-specific
- For sheet forming, deformations must be modest because even a shallow neck is a surface defect on the finished part, making the tensile test a common technological test for sheet forming [^R0317].
- Lab sheet DC04 mild steel (0.06% C, 2 mm thick) was heat treated at 600 C for 1.5 h then annealed at 150 C for 1 h for Luders band samples [^R0064].
- Clone specimens had maximum axial force about 45 N, so grips were treated as rigid [^R0006].

# Equations
- Nominal stress: $\sigma_{nom}=F/A_0$, where $F$ is force and $A_0$ initial area [^R0317].
- True stress: $\sigma=F/A$, where $A$ is current area [^R0317].
- Engineering strain: $e=(l-l_0)/l_0$, where $l$ current gauge length and $l_0$ initial gauge length [^R0317][^R0412].
- True strain: $\varepsilon=\ln(l/l_0)=\ln(1+e)$ [^R0317][^R0412][^R0339].
- Constant volume: $A_0 l_0 = A l$, with $A$ instantaneous area and $l$ instantaneous length [^R0339].
- True stress from nominal stress $s$: $\sigma_{true}=s(e+1)$ [^R0550].
- Ultimate tensile strength: $\sigma_{UTS}=P_{max}/A_0$, with $P_{max}$ maximum load [^R0412].
- Total elongation: $E_{total}=(l_{max}-l_0)/l_0\times 100$, with $l_{max}$ length after fracture [^R0412][^R0556].
- Flow curve power law: $\sigma = K\varepsilon^{n}$, with $K$ strength coefficient and $n$ strain hardening exponent [^R0349].
- Inertia scaling: $\rho_n V^{2-m} = C$, with $\rho_n$ normalised density, $V$ test velocity, $m$ rate sensitivity, $C$ constant [^R0579].

# Practical guidance
- Keep sheet forming deformations modest, since a shallow neck is a surface defect on the finished component [^R0317].
- Use FEM stress and strain plots across the neck when deriving an optimum flow curve from a tensile test [^R0317].
- Specify the crosshead speed, which is customarily about 25 mm/min, because the lower yield stress is the property most sensitive to strain rate [^R0556].
- Keep tensile specimen taper below about 5 percent to avoid centre strain concentration [^R0579].

# Related concepts

- [necking](/formability_failure/necking.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [yield strength](/plasticity/yield-strength.md)
- [r-value](/plasticity/r-value.md)
- [yield stress](/plasticity/yield-stress.md)
- [engineering stress](/plasticity/engineering-stress.md)
- [flow stress](/plasticity/flow-stress.md)
- [true stress](/plasticity/true-stress.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [strain localization](/formability_failure/strain-localization.md)
- [flow curve](/hardening_microstructure/flow-curve.md)

[^R0006]: Microstructure Clones (2025), p. 3
[^R0044]: Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter) (2000), p. 9
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 64, 65
[^R0062]: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet (2020), p. 4, 5
[^R0064]: Deformation and Fracture Lab Course: Anisotropic and heterogeneous behaviour during plastic deformation (2013), p. 3, 4, 7, 8
[^R0065]: Effect of Texture Components on the Lankford Parameters in Ferritic Stainless Steel Sheets (2012), p. 2
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 20
[^R0212]: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100) (2023), p. 2, 7, 8, 16
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 106, 113, 114, 115, 277, 278
[^R0318]: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test (2004), p. 1
[^R0339]: The Effect of Degree of Saturation of Terminal Solid Solutions on Susceptibility to Plastic Instability in Pure Shear (1971), p. 24
[^R0349]: Study of Bauschinger Effect in Various Spring Steels (1998), p. 51, 52, 59
[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 39, 40, 42, 109, 119, 120, 127, 134, 147, 148
[^R0367]: Strain Hardening Exponent for 17-4 PH Stainless Steel (BDX-613-577) (1971), p. 15
[^R0401]: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120) (2021), p. 2
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 175, 177, 178, 295
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 14, 15, 16, 17, 34, 35
[^R0417]: Yield-Point Phenomenon and Plastic Bands in Ferrite–Pearlite Steels (2022), p. 3, 6
[^R0439]: Episode 14 - Forming and Hot Stamping - presentations from FAU Erlangen and Imperial College (2021), p. 3
[^R0490]: Roll Forming Handbook (2005), p. 166, 168
[^R0513]: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming (2017), p. 3
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 163
[^R0556]: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 2, 3, 9
[^R0572]: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 2, 3
[^R0579]: Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 9, 10, 12, 13, 15, 16
