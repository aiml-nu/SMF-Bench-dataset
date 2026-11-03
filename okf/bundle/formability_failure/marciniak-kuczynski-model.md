---
type: Model
title: Marciniak-Kuczynski model
description: Imperfection-based model of localized necking in which a pre-existing thickness groove in the sheet grows until strain localizes and necking occurs, used to predict forming limit curves.
tags:
- necking
- forming limit
- imperfection
- groove
- fld
- sheet metal
aliases:
- marciniak kuczynski model
- marciniak-kuczynski model
sources:
- id: R0034
  resource: /references/R0034.md
  title: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0057
  resource: /references/R0057.md
  title: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture
- id: R0059
  resource: /references/R0059.md
  title: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models
- id: R0290
  resource: /references/R0290.md
  title: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material
- id: R0296
  resource: /references/R0296.md
  title: Investigation of a stress based failure criterion for sheet metal
- id: R0320
  resource: /references/R0320.md
  title: Forming Limit Diagram (FLD) for sheet metal forming applications
- id: R0330
  resource: /references/R0330.md
  title: Localized necking in thin sheets
- id: R0336
  resource: /references/R0336.md
  title: Analysis of necking based on a one-dimensional model
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0507
  resource: /references/R0507.md
  title: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria
- id: R0579
  resource: /references/R0579.md
  title: 'Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Marciniak-Kuczynski (M-K) model is an imperfection-based theory of localized necking in sheet metal. It assumes a pre-existing thickness groove, oriented perpendicular to the major stress, which grows until strain localizes and a neck forms [^R0034][^R0407][^R0456]. The model is used to predict forming limit curves [^R0407][^R0579].

# Key facts

### Model structure
- The sheet is divided into a non-defective region A and a groove region B, with imperfection amplitude f = s(B)/s(A) and 0 < f < 1 [^R0407].
- The groove is oriented at 90 degrees to the major principal stress direction [^R0034].
- Necking results from thickness strain accumulating faster in the groove than in region A [^R0407][^R0059].
- Force equilibrium across the groove interface and strain compatibility with the matrix constrain the groove stress ratio, while the matrix principal stress ratio is held constant [^R0407].
- At onset of necking, region B has reached its limit load in the x1 direction, region A becomes rigid, and B deforms plastically [^R0407].
- The imposed condition is isostrain along the sheet and isoload across the defect [^R0579].
- The defect is infinitely long with constant bulk stress paths, which overstates its impact; finite-defect FEM gives higher limit strains than M-K for f = 0.98 [^R0579].

### Necking criteria
- Incipient necking is defined when the strain rate ratio dB11/dB22 exceeds a predefined value, usually 10 [^R0407].
- Localisation in practice is taken when the groove-to-sound principal strain ratio exceeds about 10 [^R0407][^R0412].
- Necking is declared when the strain increment in the groove reaches ten times that of the homogeneous zone [^R0059][^R0055].
- Necking is declared when the groove-to-matrix strain increment ratio falls below 0.1 in one formulation [^R0034], and is flagged when that ratio exceeds about 100 in another, with the limit state then taken from matrix strains [^R0407]. These sources disagree on the threshold and the direction of the ratio.
- Failure is taken when the strain rate inside the band exceeds about 20 times that outside it [^R0406].
- The limit strains are the homogeneous-zone strains at the moment the criterion is met [^R0034].

### Imperfection parameter
- The initial defect is f0 = t0^B / t0, a user-defined non-physical equivalent heterogeneity, typically between 0.99 and 1 [^R0337].
- Predicted limit strains depend strongly on the arbitrarily postulated initial defect size [^R0337][^R0320].
- Predictions approach bifurcation results as the initial imperfection tends to zero [^R0337].
- Kuroda and Tvergaard used f = 0.999 to predict non-proportional forming limits [^R0290].
- For DP980 with Yld2000-2d, an initial imperfection of 0.9995 gave the best agreement with experiment [^R0034].
- Increasing the initial imperfection raises calculated forming limit stresses over all stress states [^R0034].
- The inhomogeneity must act over a length scale of at least several sheet thicknesses for the plane stress assumption to hold [^R0456][^R0455].
- The imperfection factor is sensitive and often criticised as over-sensitive [^R0320].

### Strain path and FLD behaviour
- The model explains the rise in forming limit as the strain ratio moves from plane strain toward balanced biaxial tension, via a linear thinned trough perpendicular to the major principal strain [^R0456].
- The original formulation overestimates the FLD on the left side (negative minor strains); allowing band orientation to evolve with strain corrects this, as in the Hutchinson and Neale extension [^R0337][^R0412].
- Predicted plane strain limit is always less than n for steel, so FLDs are too low near plane strain and too high near balanced biaxial tension [^R0456].
- For isotropic materials the model predicts limit strain increasing with biaxiality, whereas experiments often show it nearly independent of or decreasing with biaxiality [^R0456][^R0455].
- The model predicts lower limit strains than maximum force criteria in plane strain tension and over-predicts the Hora FLD for uniaxial and balanced biaxial tension [^R0337].
- The model can handle all strain paths relevant to automotive stamping with relatively high accuracy, and predictions remain in strain space [^R0290].
- The model captures prestrain effects on FLC location and shape [^R0296].
- With Hill's criterion, larger averaged anisotropy R flattens the right side of the FLD and lowers major strain [^R0296].
- The predicted FLC shape is similar to FEM and Monte Carlo predicted FLDs [^R0579].

### Experimental agreement and criticism
- The model has been used intensively for about five decades to calculate FLCs [^R0407].
- For AA6016-T4 (1 mm), predictions agreed very well with experiments [^R0407].
- For DC01 one study gave a 21.3% error in FLC0 and results far from experiment [^R0059].
- Azrin and Backofen found the thickness imperfection needed to match observed limit strains was much larger than measured thickness variations [^R0456][^R0455][^R0330].
- Experiments on grooved steel did not support the strong sensitivity to imperfection size, which led to attributing the imperfection to metallurgical variations [^R0456].
- The model is criticised for its unrealistic assumption of a pre-existing defect, which motivated adding void concentration to the defective zone [^R0407].
- The model cannot localise for geometrically homogeneous sheets (eta = 1) [^R0407].
- Predictions are sensitive to the constitutive equations and the non-homogeneity parameter [^R0407][^R0059].

### Constitutive coupling
- The approach is widely used because it is compatible with virtually any constitutive model [^R0337].
- It can be coupled with damage and strain rate sensitivity because constitutive laws do not appear explicitly in the criterion [^R0337].
- Warm forming limits of AZ31B were predicted with an asymmetric yield function and an initial imperfection factor, compared with experiments from 25 to 300 °C [^R0055].
- The M-K and bifurcation analyses share common features because their governing equations are formally analogous [^R0337].
- The framework needs a prior forming limit curve to calibrate the analytical model [^R0507].

# Equations
- Initial imperfection thickness ratio: $f_0 = t_B/t_A$, where $t_B$ is the groove thickness and $t_A$ the homogeneous-region thickness [^R0034][^R0579][^R0412].
- Alternative imperfection factor: $f_0 = h_b(0)/h_0$, where $h_b(0)$ is initial band thickness and $h_0$ the initial sheet thickness outside the groove [^R0406].
- Geometrical non-homogeneity: $\eta = s_0^b/s_0^a$, the ratio of initial groove thickness to sound-region thickness [^R0407].
- Force equilibrium across regions A and B: $\sigma_{1A}\exp(\varepsilon_{3A}) = \sigma_{1B}\exp(\varepsilon_{3B}) f_0$, where $\sigma_1$ is major stress and $\varepsilon_3$ thickness strain [^R0059].
- Evolution of defect ratio: $f = f_0\exp(\varepsilon^B_{33}-\varepsilon_{33})$, where $f_0$ is the initial ratio and $\varepsilon_{33}$ the thickness strain in the band and safe zone [^R0337].
- Band orientation evolution (Hutchinson-Neale): $\tan\theta = e^{(1-\beta)\varepsilon_{11}}\tan\theta_0$, where $\theta_0$ is initial orientation, $\beta$ the strain ratio and $\varepsilon_{11}$ the major strain [^R0337].
- Matrix stress-ratio condition: $\rho_{(A)}G_1(\varphi_{(A)})-G_2(\varphi_{(A)})=0$, where $\rho_A$ is the imposed strain-path ratio and $G_1$, $G_2$ are strain-ratio functions of stress ratio $\varphi$ [^R0407].
- Matrix strain increments: $\Delta\varepsilon^{(A)}_a=\Delta\bar\varepsilon^{(A)}G_a(\varphi_{(A)})$, $a=1,2$, from the equivalent strain increment and stress-ratio flow functions [^R0407].

# Practical guidance
- Solve the groove model incrementally, increasing the matrix equivalent strain in steps of about 1e-3 to 1e-4 and solving the groove strain increment by bisection with bracketing [^R0407].
- Vary the defect angle from 0 to 90 degrees to find the minimum limit strain [^R0055].
- Choose the initial imperfection to fit experimental data, since the result is sensitive to it [^R0320][^R0034].

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [necking](/formability_failure/necking.md)
- [localized necking](/formability_failure/localized-necking.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [strain localization](/formability_failure/strain-localization.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [imperfection sensitivity](/formability_failure/imperfection-sensitivity.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [forming limit stress diagram](/formability_failure/forming-limit-stress-diagram.md)
- [yield surface](/plasticity/yield-surface.md)
- [ductile failure criterion](/formability_failure/ductile-failure-criterion.md)

[^R0034]: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel (2015), p. 3, 4, 10
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 139, 140
[^R0059]: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models (2024), p. 14, 15, 21, 22
[^R0290]: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material (2024), p. 1, 3, 10
[^R0296]: Investigation of a stress based failure criterion for sheet metal (2008), p. 2, 5, 16, 22
[^R0320]: Forming Limit Diagram (FLD) for sheet metal forming applications (2021), p. 5
[^R0330]: Localized necking in thin sheets (1975), p. 1, 2
[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 10, 11, 16
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 197, 198
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 238, 239, 257, 258, 259, 261, 262, 283, 284, 288, 289, 290
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 178, 179
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 259, 262
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 259, 262, 290, 295, 304, 308, 309, 410, 411
[^R0507]: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria (2021), p. 1, 5
[^R0579]: Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 23, 24, 25, 26, 27
