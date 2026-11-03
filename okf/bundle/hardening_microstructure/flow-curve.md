---
type: Property
title: flow curve
description: The flow curve is the relation between flow stress and plastic strain of a metal, obtained from standard tests and used as the key material input for forming and springback simulation.
tags:
- flow curve
- hardening
- stress-strain
- springback
- material model
- sheet metal
sources:
- id: R0044
  resource: /references/R0044.md
  title: 'Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter)'
- id: R0060
  resource: /references/R0060.md
  title: Sheet failure prediction during forming of advanced high strength steels
- id: R0084
  resource: /references/R0084.md
  title: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem
- id: R0092
  resource: /references/R0092.md
  title: Springback compensation for spring steels
- id: R0275
  resource: /references/R0275.md
  title: Strain path dependence of flow curves
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0421
  resource: /references/R0421.md
  title: 'Sheet metal forming of magnesium wrought alloys: formability and process technology'
- id: R0427
  resource: /references/R0427.md
  title: Investigation of the thermo-mechanical properties of hot stamping steels
- id: R0431
  resource: /references/R0431.md
  title: A review on hot stamping
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
- id: R0501
  resource: /references/R0501.md
  title: An experimental study on the comparative assessment of hydraulic bulge test analysis methods
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The flow curve describes the relation between flow stress and plastic strain of a metal, and it depends on strain rate and temperature in addition to strain. It is determined from tensile, compression, upsetting, plane strain upsetting, torsion and bulge tests, and it is the basic material input for forming analysis and springback prediction. Its shape is fitted with constitutive laws such as the Hollomon power law.

# Key facts

### Dependence on strain, strain rate and temperature
- Flow stress generally increases with strain at room temperature; true stress keeps rising after necking starts whereas nominal stress peaks [^R0317]
- In cold forming flow stress depends mainly on strain and is approximately independent of strain rate and temperature [^R0317]
- In hot forming strain rate and temperature are the main factors affecting flow stress, and it is less sensitive to strain, so flow curves are recorded at constant strain rate and temperature [^R0317]
- Flow stress depends on strain, strain rate and temperature; the power law and Hensel-Spittel forms are common constitutive equations [^R0317]
- Stresses and attainable strains of magnesium sheet depend largely on forming temperature [^R0421]
- Flow curves of 22MnB5 at different temperatures and strain rates show strong influence of these parameters on flow behaviour [^R0431]

### Test methods
- The flow curve is determined from tensile testing, compression testing or torsion testing and is corrected by FEA for inhomogeneous deformation [^R0317]
- Flow curves are determined by tensile tests, upsetting of cylindrical specimens, plane strain upsetting, upsetting at elevated temperatures, torsion tests and special methods, and separately for sheet metal [^R0044]
- Flow curves of DP780, DP1000 and TRIP800 were obtained from tensile tests (with optical strain measurement), extensometer tests and compression tests, and compared [^R0060]
- The flow curve can be identified from three-point bending experiments using the method of Hartmann et al. (2024) [^R0092]
- True stresses were calculated from force measurements and true strains from digital image correlation; the flow curves were smoothed with a spline in MATLAB due to serrations [^R0451]
- True stress and strain values for flow curves are derived from load cell and optical strain data, following published procedures [^R0427]
- Flow curves from the bulge test are plotted from strain and stress calculated at each stage of bulging using pressure, dome height, bulge radius and apex thickness [^R0501]

### Disagreement between tests
- Standard flow curves for a material can be obtained from compression, tension and torsion tests, and these three curves can differ [^R0275]
- Flow curves from uniaxial tension and torsion diverge with strain, with the torsion curve lying lower, due to texture and dislocation microstructure differences [^R0275]
- Flow curves from different tests do not agree because of stress state, yield criterion assumptions, anisotropy, experimental error and temperature effects, so no single test is best [^R0501]

### Role in springback and simulation
- The flow curve k_f is one of the material and process parameters that influence the stress state after forming and therefore springback [^R0084]
- The identified flow curve must be integrated into the process numerical model so that springback is predicted for the actual material and tool [^R0092]
- Flow curve variants are used to generate a numerical database mapping springback over bending angles [^R0092]
- Thermo-mechanical flow data are needed for reliable numerical process modelling of hot stamping along with thermal and friction properties [^R0427]
- Anisotropy and flow curves are the characteristic values needed for a detailed description of magnesium sheet deformation [^R0421]

### Fitting laws
- The Hollomon power law is used to fit the flow curve of the tested steels [^R0060]
- For TRIP800 a Voce hardening law was also used to fit the flow curve when computing forming limit stress curves [^R0060]

# Equations
- Hollomon hardening law: $\sigma = K\varepsilon^{n}$, where $\sigma$ is the true flow stress, $K$ the strength coefficient, $\varepsilon$ the true plastic strain and $n$ the strain hardening exponent [^R0060][^R0317][^R0501]

# Practical guidance
- A flow curve from a test resembling the actual forming process is a practical first approximation, e.g. a torsion test for blanking and a compression test for rolling [^R0275]
- For hot alloys the tensile-test flow curve must be smoothed where serrations occur [^R0451]

# Related concepts

- [tensile test](/testing_characterisation/tensile-test.md)
- [torsion test](/testing_characterisation/torsion-test.md)
- [stack compression test](/testing_characterisation/stack-compression-test.md)
- [Voce hardening law](/hardening_microstructure/voce-law.md)
- [material modelling](/process_design_simulation/material-modelling.md)
- [springback](/springback_residual/springback.md)
- [three-point bending test](/testing_characterisation/three-point-bending-test.md)
- [numerical springback prediction](/process_design_simulation/numerical-springback-prediction.md)
- [springback database](/process_design_simulation/springback-database.md)
- [strain path dependence](/plasticity/strain-path-dependence.md)
- [hollomon flow function](/plasticity/hollomon-flow-function.md)
- [hydrostatic stress effect on flow stress](/plasticity/hydrostatic-stress-effect-on-flow-stress.md)

[^R0044]: Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter) (2000), p. 9
[^R0060]: Sheet failure prediction during forming of advanced high strength steels (2012), p. 3, 4, 5
[^R0084]: Springback and compensation in sheet metal forming reconsidered as an ill-posed problem (2021), p. 4
[^R0092]: Springback compensation for spring steels (2024), p. 2, 3
[^R0275]: Strain path dependence of flow curves (1991), p. 3, 5
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 103, 104, 118, 466, 468, 469, 474, 476
[^R0421]: Sheet metal forming of magnesium wrought alloys: formability and process technology (2001), p. 2
[^R0427]: Investigation of the thermo-mechanical properties of hot stamping steels (2006), p. 1, 3
[^R0431]: A review on hot stamping (2010), p. 15
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 6
[^R0501]: An experimental study on the comparative assessment of hydraulic bulge test analysis methods (2011), p. 1, 2, 10
