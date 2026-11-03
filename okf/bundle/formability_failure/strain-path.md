---
type: Phenomenon
title: strain path
description: The history of principal strain components (major and minor strain) an element undergoes during forming, which controls formability, forming limits and failure location.
tags:
- strain path
- formability
- forming limit
- nonlinear strain
- multistage forming
- beta ratio
sources:
- id: R0060
  resource: /references/R0060.md
  title: Sheet failure prediction during forming of advanced high strength steels
- id: R0069
  resource: /references/R0069.md
  title: 'A Comprehensive Benchmark Dataset for Sheet Metal Forming: Advancing Machine Learning and Surrogate Modelling in Process Simulations'
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0120
  resource: /references/R0120.md
  title: A sheet metal necking formability diagram for nonlinear strain paths
- id: R0132
  resource: /references/R0132.md
  title: 'Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress'
- id: R0285
  resource: /references/R0285.md
  title: Plastic Instability of Sheet Metals under Simple and Complex Strain Paths
- id: R0286
  resource: /references/R0286.md
  title: 'Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework'
- id: R0289
  resource: /references/R0289.md
  title: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel
- id: R0290
  resource: /references/R0290.md
  title: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material
- id: R0292
  resource: /references/R0292.md
  title: 'Numerical assessment of residual formability in sheet metal products: Towards design for sustainability'
- id: R0293
  resource: /references/R0293.md
  title: Determination of Forming Limit Curves - Strain Path and Failure Analysis
- id: R0298
  resource: /references/R0298.md
  title: Comparison of nonlinear strain path correction models for the FLD characterization
- id: R0303
  resource: /references/R0303.md
  title: Path independent forming limits in strain and stress spaces
- id: R0342
  resource: /references/R0342.md
  title: 'Damage in sheet metal forming: prediction of necking phenomenon'
- id: R0357
  resource: /references/R0357.md
  title: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Strain path is the history of principal strain components experienced by a material element during forming. It is commonly expressed as the ratio beta of minor to major strain, and a constant beta gives a linear strain path. Changes in this history, such as pre-straining or two-stage forming, alter formability, forming limits and the location of failure.

# Key facts

### Definition and characterization
- Strain path is the history of major and minor strain in an element, and it is linked to the forming limit diagram [^R0132][^R0412][^R0456]
- Beta = eps2/eps1 generally ranges from 1 (equal biaxial stretching) to -2 (uniaxial compression) in sheet forming [^R0132][^R0342]
- A constant beta is a linear strain path; a change of slope (nonlinear path) requires careful treatment because it can alter forming limit behaviour [^R0132][^R0412][^R0298]
- Under plane stress, only in-plane strains are considered for steel sheet stamping [^R0357]
- In the RD-TD sheet plane, a strain path is described by its magnitude and angle to the rolling direction; a study varied the angle from 0 to 345 degrees and mapped it to stress triaxiality [^R0357]
- Major and minor strains are obtained from the element strain tensor in the element coordinate system, ignoring through-thickness strain under plane stress, using eigenvalues of the 2x2 matrix [^R0069]
- Tensile, notched tensile and hydraulic bulge tests give linear strain paths [^R0293][^R0298]
- Nakajima tests give nonlinear strain paths due to pre-stretching, bending over the punch and friction; beta changes continuously during the test [^R0293][^R0298][^R0132]
- In a Nakajima test strain paths are not continuously linear, with initial pre-stretching followed by an almost linear segment until necking [^R0293]
- Under radial loading with differential hardening, a strain path can momentarily become parallel to an orthotropic axis [^R0286]
- Under equibiaxial tension in isotropic material, strain paths are linear; in general they are curved [^R0286]

### Effect on formability and forming limits
- Traditional forming limit curves assume approximately linear strain paths; multistage forming produces nonlinear paths for which those curves are not sufficient [^R0120][^R0292]
- Formability depends strongly on strain path and strain history [^R0285][^R0456][^R0060]
- Uniaxial prestrain followed by balanced biaxial stretching considerably increases limit strains at onset of necking [^R0285]
- Balanced biaxial prestrain followed by uniaxial tension causes premature instability [^R0285]
- A change of strain path towards plane strain significantly reduces plastic stability [^R0285]
- Strain path is the most important industrial parameter controlling plastic instability in multiple stage forming operations [^R0285]
- Uniaxial prestrain followed by plane-strain stretching gives a lower forming limit than the reference curve, whereas uniaxial prestrain followed by equibiaxial stretching gives much higher limits [^R0455]
- Enhanced formability was reported when drawing is followed by stretching, while decreased formability occurred for the opposite order [^R0120]
- Nonlinear paths move the strain away from the linear path assumed by the Nakajima FLC, and the localization of necking depends on path history [^R0293]
- Nonlinear paths make the limit state ambiguous, so a linear path is considered desirable for determining a forming limit curve [^R0293]
- Models such as Swift, Hill, Storen-Rice and Marciniak-Kuczynski were developed for proportional strain paths [^R0290]
- Hill 48 underestimates formability for extreme strain paths in an aluminium sheet, relative to the Banabic result [^R0342]
- Formability in multistage forming depends on the strain path, captured by a reformability index through the beta ratio [^R0292]

### Industrial occurrence
- Most material positions in a front fender panel have monotonic strain paths, but a few show strongly varying paths [^R0456][^R0455]
- In stamping, the strain path often remains linear early on but gradually curves towards plane strain [^R0285]
- Most at-risk strains in automotive parts include a substantial nonlinear component, in regions of late contact with 3D tooling and where metal flows between tool regions [^R0303]
- A nonlinear prestrain-then-deform path allowed stretching of a quarter panel to thinning strains up to 60% with near-zero minor strain, although the zero-prestrain FLD0 was about 37% [^R0303]
- A critical rear quarter panel position was first uniaxially stretched then nearly plane-strain stretched; changing the cam trim line shifted the path to gain a 0.07 safety margin in major strain [^R0456]
- Typical deep drawing locations include equi-biaxial stretching at the cup pole, plane strain in the side wall, drawing in the flange, and uniaxial compression at the flange edge [^R0412]
- Pre-stretching of a specimen sets the starting point of the strain path [^R0293]

### Advanced high strength steels and transformation
- Strain path effects on formability of AHSS are a central topic [^R0060]
- Linear, bilinear and nonlinear strain paths in T-shape stamping affect the amount of martensite transformation [^R0289]
- Plane strain following a linear path gave the smallest austenite decrease of the tested cases [^R0289]
- For similar final effective strain, a linear biaxial path gave a 47% RAVF decrease at effective strain 0.169, whereas a bilinear path needed effective strain 0.35 to reach the same decrease [^R0289]
- Biaxial deformation with a slow initial rise in major strain followed by a rapid rise gave the largest RAVF decrease [^R0289]
- Where minor strain levels are comparable, similar RAVF decreases result regardless of linear or bilinear path, suggesting transformation under biaxial tension is more sensitive to minor strain [^R0289]
- The direction of planar strain increment in the sheet plane determines transformation rate and equivalent strain in high formability steels [^R0289]

### Other
- Cyclic torsion effects on yield surface evolution reflect the interplay between loading direction and strain path [^R0100]
- Strain path angle affects the mapping to stress triaxiality, with positive triaxiality for tension-dominated paths and negative for compression-dominated paths [^R0357]

# Equations
- Strain path ratio: $\beta=\frac{\varepsilon_2}{\varepsilon_1}=\frac{\ln(d_2/d_0)}{\ln(d_1/d_0)}$, where $\varepsilon_2$ is minor strain, $\varepsilon_1$ is major strain, $d_0$ the initial grid dimension and $d_1$, $d_2$ the deformed dimensions [^R0132]
- Proportional (linear) strain path: $\rho=\frac{d\varepsilon_2}{d\varepsilon_1}=\text{constant}$, where $\rho$ is the ratio of minor to major principal strain increments [^R0285]
- Equivalent strain for a planar strain path of magnitude $\varepsilon$ at angle $\alpha$ to the rolling direction, assuming incompressible flow: $\bar{\varepsilon}=\left(\frac{2}{3}(2+\sin^2\alpha)\right)^{1/2}\cdot\varepsilon$ [^R0357]

# Practical guidance
- Use a linear strain path where possible when determining a forming limit curve, since it gives a consistent limit state [^R0293][^R0412]
- Important formability increases may be achieved by careful specification of strain path in multiple stage forming operations [^R0455]
- Account for multiple strain paths in multistage forming rather than assuming a single linear path [^R0292]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [nakajima test](/testing_characterisation/nakazima-test.md)
- [necking](/formability_failure/necking.md)
- [plane strain](/plasticity/plane-strain.md)
- [uniaxial tension](/testing_characterisation/uniaxial-tension.md)
- [yield locus](/plasticity/yield-locus.md)
- [deformation mode](/plasticity/deformation-mode.md)
- [deformation-induced martensite transformation](/hardening_microstructure/deformation-induced-martensite-transformation.md)
- [equivalent strain](/plasticity/equivalent-strain.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [marciniak test](/testing_characterisation/marciniak-test.md)

[^R0060]: Sheet failure prediction during forming of advanced high strength steels (2012), p. 5, 6
[^R0069]: A Comprehensive Benchmark Dataset for Sheet Metal Forming: Advancing Machine Learning and Surrogate Modelling in Process Simulations (2025), p. 4
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 11
[^R0120]: A sheet metal necking formability diagram for nonlinear strain paths (2019), p. 3, 7, 12
[^R0132]: Mechanics of Sheet Metal Forming, Week 3 Lecture 6: Sheet Deformation in Plane Stress (), p. 5, 7
[^R0285]: Plastic Instability of Sheet Metals under Simple and Complex Strain Paths (1984), p. 1, 2, 8
[^R0286]: Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework (1992), p. 5, 8
[^R0289]: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel (2018), p. 10, 11, 12
[^R0290]: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material (2024), p. 1
[^R0292]: Numerical assessment of residual formability in sheet metal products: Towards design for sustainability (2016), p. 2, 4
[^R0293]: Determination of Forming Limit Curves - Strain Path and Failure Analysis (2022), p. 1, 2, 3, 5, 6, 7
[^R0298]: Comparison of nonlinear strain path correction models for the FLD characterization (2025), p. 1, 3, 4
[^R0303]: Path independent forming limits in strain and stress spaces (2012), p. 2, 3
[^R0342]: Damage in sheet metal forming: prediction of necking phenomenon (2001), p. 8, 11
[^R0357]: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels (2023), p. 34, 37, 38
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 87, 88, 89, 90, 91
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 24, 315, 323, 327
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 28, 29, 315, 325, 327
