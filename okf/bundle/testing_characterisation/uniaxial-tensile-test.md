---
type: Test Method
title: uniaxial tensile test
description: Uniaxial tensile test pulls a sheet specimen along one axis, often at several angles to the rolling direction, to obtain yield stress, r-values, hardening and formability data for constitutive and forming models.
tags:
- tensile test
- anisotropy
- yield stress
- r-value
- hardening
- ASTM E8
sources:
- id: R0033
  resource: /references/R0033.md
  title: 'Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review'
- id: R0035
  resource: /references/R0035.md
  title: An anisotropic yield criterion for sheet metals
- id: R0042
  resource: /references/R0042.md
  title: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
- id: R0052
  resource: /references/R0052.md
  title: 'Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach'
- id: R0059
  resource: /references/R0059.md
  title: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models
- id: R0293
  resource: /references/R0293.md
  title: Determination of Forming Limit Curves - Strain Path and Failure Analysis
- id: R0324
  resource: /references/R0324.md
  title: Stress Update Algorithm for Non-Associated Flow Metal Plasticity
- id: R0354
  resource: /references/R0354.md
  title: Research on Springback Simulation in Rubber Diaphragm Forming of Aircraft U-Shaped Parts Based on Autoform
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0421
  resource: /references/R0421.md
  title: 'Sheet metal forming of magnesium wrought alloys: formability and process technology'
- id: R0423
  resource: /references/R0423.md
  title: Tensile deformation behavior of aluminum alloys at warm forming temperatures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The uniaxial tensile test pulls a sheet specimen along one axis to measure its stress-strain response. Specimens are commonly cut at 0, 45 and 90 degrees to the rolling direction to obtain directional yield stresses and Lankford r-values [^R0035][^R0042][^R0354]. The results feed anisotropic yield criteria, hardening laws, GTN damage calibration and forming limit characterisation [^R0047][^R0406][^R0407][^R0293].

# Key facts

### Test procedure and specimen
- Standard specimens have a gauge length of about 50 mm and width of about 12.5 mm, with a cross-head speed of about 1 mm per minute; strain rate is v divided by gauge length [^R0412].
- A 50 mm test length follows DIN 50125 [^R0293]; ASTM E8 tests were run at 10 mm/min to fracture with at least three repeats and a 50 mm extensometer [^R0059].
- Tests used ASTM E8 or ASTM E517 in a universal testing machine [^R0033].
- Specimens with 50 mm initial length were laser cut, edge milled and given a stochastic black-on-white pattern for DIC strain measurement [^R0052].
- Sharp corners and burrs on sheared edges act as notches and cause premature failure outside the gauge; edges must be smooth and radiused [^R0412].
- A load cell records force over time; with the traverse path this gives the stress-strain diagram [^R0052].
- Optical or 3D digital image correlation is used to measure strain [^R0293][^R0354].
- Steel was strained at 0.4 %/s and aluminium at 0.667 %/s [^R0052]. Tests at 22 degrees C used a crosshead velocity of 0.05 mm/s [^R0406].
- Steel specimens were loaded at 90 degrees to rolling direction and aluminium at 0 degrees, along the preferred failure direction [^R0052].
- The Nakajima specimen was cut along the weakest rolling direction and tested in that configuration [^R0293].

### Measured quantities
- Yield stress, tensile strength, elongation and hardening parameters of sheet are obtained [^R0412][^R0406][^R0059].
- Uniform elongation is the strain at maximum engineering stress; total elongation is the elongation at fracture. Their difference is linked to the strain hardening exponent n [^R0412].
- Yield stresses were taken at 0.2 percent plastic strain and 0.5 percent total strain in rolling, diagonal and transverse directions for DC06 of 0.8 mm thickness [^R0324].
- Example values for A6XXX-T4 were 125, 123 and 122 MPa at 0, 45 and 90 degrees; SPCE gave 180, 188 and 184 MPa [^R0035].
- For DC01 (0.6 mm) the yield stress was 204.3 MPa, tensile stress 335.9 MPa, uniform elongation 0.241 and elastic modulus 194.7 GPa [^R0059].
- Measured yield stresses and r-values serve as input data for numerical identification of yield criteria [^R0035][^R0042].
- Uniaxial tests are used for the negative minor-strain part of the forming limit diagram, with optical strain measurement [^R0293].

### Fitting data selection
- For AA6016-T4, 16 fitting data (uniaxial yield stresses and R-values at 0 to 90 degrees in 15-degree steps, plus equi-biaxial data) caused overfitting, making predicted yield stress inconsistent at 0, 45 and 90 degrees [^R0047].
- For AA2090-T3, 12 data (10 uniaxial and 2 equi-biaxial) were recommended [^R0047].
- Data at 0, 15, 30, 45, 60, 75 and 90 degrees were used for fitting yield stress and R-value [^R0047].

### Hardening and damage models
- The Swift law k = b(c + epsilon)^n is a three-parameter hardening law fitted using the instability criterion and n [^R0406].
- Swift and Hockett-Sherby models are fitted using yield strength, tensile strength and uniform elongation [^R0406].
- GTN parameters can be calibrated by fitting simulated force-displacement curves to uniaxial tensile results. Identifying all parameters at once is inefficient and non-unique. Typically four or five of f0, fc, ff, fN, SN and eN are calibrated while the others are fixed from literature [^R0407].

### Elevated temperature and magnesium
- Flow curves of AZ31B sheet (1.0 mm) were determined at several temperatures per EN 10002 part 5, and tests at different velocities gave strain-rate sensitivity [^R0421].
- A short gauge specimen gave high strain rates and reduced temperature gradients; its elongation is not comparable to standard ASTM specimens [^R0423].
- Specimens were heated rapidly by preheated grips in a clamshell furnace, reaching equilibrium in about 2 minutes to preserve the rolled microstructure [^R0423].
- Temperature control error was about 5 C and the thermocouple difference across the gauge was held within 3 C [^R0423].
- The test ranks relative formability of sheet alloys; strain hardened 5xxx alloys outperformed precipitation hardened Al 6111-T4 [^R0423].

# Equations
- Swift flow stress law: $k_f = b\,(c+\varphi_v)^n$, where $k_f$ is flow stress, $b$ and $c$ are material constants, $\varphi_v$ is true strain and $n$ is the strain hardening exponent [^R0406].
- Strain hardening exponent: $n = \frac{d \ln \sigma}{d \ln \epsilon}$, the slope of ln(true stress) versus ln(true strain) in the plastic region [^R0412].

# Practical guidance
- Use smooth, radiused edges so that burrs do not cause failure outside the gauge region [^R0412].
- Choose 16 fitting data with care; 16 uniaxial and equi-biaxial data overfitted AA6016-T4, while 12 data were recommended for AA2090-T3 [^R0047].
- Calibrate only four or five GTN parameters from a tensile test and fix the others from literature [^R0407].

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [r-value](/plasticity/r-value.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [anisotropy coefficient](/plasticity/anisotropy-coefficient.md)
- [yield locus](/plasticity/yield-locus.md)
- [parameter identification by error minimisation](/testing_characterisation/parameter-identification-by-error-minimisation.md)
- [identification of yield parameters](/testing_characterisation/identification-of-yield-parameters.md)
- [yield function](/plasticity/yield-function.md)

[^R0033]: Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review (2016), p. 3
[^R0035]: An anisotropic yield criterion for sheet metals (2004), p. 3
[^R0042]: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions (2000), p. 4, 5, 6
[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 10, 16
[^R0052]: Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach (2023), p. 4
[^R0059]: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models (2024), p. 5, 6
[^R0293]: Determination of Forming Limit Curves - Strain Path and Failure Analysis (2022), p. 4
[^R0324]: Stress Update Algorithm for Non-Associated Flow Metal Plasticity (2012), p. 3
[^R0354]: Research on Springback Simulation in Rubber Diaphragm Forming of Aircraft U-Shaped Parts Based on Autoform (2025), p. 4, 5
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 100, 101
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 142
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 153, 154
[^R0421]: Sheet metal forming of magnesium wrought alloys: formability and process technology (2001), p. 2
[^R0423]: Tensile deformation behavior of aluminum alloys at warm forming temperatures (2003), p. 1, 2, 8
