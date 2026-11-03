---
type: Test Method
title: hydraulic bulge test
description: Hydraulic bulge test inflates a clamped sheet with fluid pressure to give near-balanced biaxial stress-strain behaviour, hardening beyond uniform elongation and biaxial yield data until fracture.
tags:
- bulge test
- biaxial
- flow curve
- yield locus
- forming limit
- sheet testing
aliases:
- bulge test
sources:
- id: R0034
  resource: /references/R0034.md
  title: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0106
  resource: /references/R0106.md
  title: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal
- id: R0293
  resource: /references/R0293.md
  title: Determination of Forming Limit Curves - Strain Path and Failure Analysis
- id: R0298
  resource: /references/R0298.md
  title: Comparison of nonlinear strain path correction models for the FLD characterization
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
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
- id: R0499
  resource: /references/R0499.md
  title: 'A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing'
- id: R0501
  resource: /references/R0501.md
  title: An experimental study on the comparative assessment of hydraulic bulge test analysis methods
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The hydraulic bulge test clamps a sheet over a die cavity and inflates it with fluid pressure until it bulges into a dome and fractures. It gives near-balanced biaxial stress and strain, so it is used to derive biaxial stress-strain curves and yield data. Pressure, dome height or radial displacement and thickness are recorded and converted to stress and strain. [^R0293][^R0412][^R0499][^R0106]

# Key facts

### Purpose and advantages
- Proposed, together with tensile and notched tensile tests, to replace Nakajima tests for characterising the failure limit of ductile steels. [^R0293]
- Advantages include a constant strain rate, almost frictionless forming, and use in standardised material characterisation of elastic-plastic behaviour. [^R0293]
- No punch exists, so forming limit strains obtained are independent of friction. [^R0412][^R0499]
- Gives flow stress data at higher strains than uniaxial tension: tensile tests are limited to about 30% strain, whereas bulge tests reach roughly 70% before bursting. [^R0501]
- Pure stretch (diaphragm) forming is used mainly to determine work-hardening to larger plastic strains than simple tension reaches. [^R0456]
- Identifies hardening beyond uniform elongation and the biaxial yield locus. [^R0055]
- Used with uniaxial tension to determine yield function parameters, and the uniaxial and bulge data identified the Cazacu-Barlat parameters for AA6016-T4. [^R0047]
- The equibiaxial bulge test measures the biaxial yield stress sB needed to identify the Hill 1948 criterion. [^R0353]
- Biaxial yield stress from bulge data strongly controls the accuracy of minor strain predictions with the BBC 2005 criterion. [^R0353]

### Stress and strain state
- Gives membrane stresses and thickness strains simultaneously. [^R0034]
- Combined with a uniaxial tensile test, characterises stress-strain behaviour in biaxial deformation, with balanced biaxial stretching at beta = 1. [^R0412]
- Near-balanced biaxial stress from applied pressure under membrane theory. [^R0106]
- Strain varies radially from balanced biaxial at the crown to plane strain near the clamped edge, so local thickness must be estimated assuming constant volume. [^R0106]
- The stress state at the pole is often assumed balanced biaxial tension, which requires measuring pressure, polar radius of curvature and polar thickness. [^R0455]
- Strain paths are considered linear, unlike Nakajima tests. [^R0298]
- At the bulge apex sheet thinning is maximal, making it the preferential site for plastic instability and failure. [^R0407]

### Measurements and corrections
- Bulge tests give internal pressure, radial displacement and centre thickness, from which effective stress and strain are calculated. [^R0406]
- Measuring the polar radius of curvature is difficult to do accurately; it required months of work to become trustworthy. [^R0455][^R0456]
- Bending affects forming limits and produces a through-thickness stress gradient. [^R0106]
- Thickness strain is computed from blank thickness via the plastic incompressibility relation, ignoring bending and elastic strains in the conventional method. [^R0055]
- Conventional evaluation gave differing hardening curves for 100 mm and 200 mm die diameters on 1.5 mm HTC780C steel. The 100 mm die gave 20 to 30 MPa higher strength at high strain, and the differences vanished when elastic, bending and pressure-surface corrections were applied. [^R0055]
- The bulge test has no standard analysis procedure; numerous approaches exist for converting dome height and pressure to stress and strain. [^R0501]
- Through-thickness compression testing gave biaxial curves in good agreement with bulge data and was suggested as a preferable alternative. [^R0455]

### Setup examples
- Circular blank of 395 mm diameter clamped between blank holder and a 200 mm die with 28 mm die radius, with a blank holder force of 3500 kN; oil pressure raised until cracking. Strain rate measured optically per ISO 16808. [^R0293]
- Sheet clamped with blank holder and draw bead; a lock bead prevents slippage at the edge. [^R0412]
- Elliptical die geometries with a large axis of 150 mm and small axis between 50 and 150 mm cover plane tension (excluded) to equibiaxial stretching. [^R0298]
- Varying the eccentricity of an elliptical die aperture gives different tension-tension load paths. [^R0407]
- In one study the die cavity diameter was 100 mm, maximum pressure 124 MPa, and temperature range 20 to 400 C; strain rate was controlled by a PID loop on dome height, limited to 10^-3 per second. [^R0501]
- Flow curves are usually fitted to Hollomon's equation for finite element analysis. [^R0501]

### Behaviour and failure
- Pressure is raised until the specimen fractures at the bulge centre while top surface strains are monitored. [^R0499]
- The pressure drops suddenly when a crack appears. [^R0034]
- With annealed material a maximum in fluid pressure may signal instability, but most materials continue straining under falling pressure. [^R0456]
- In welded tubes, bulge tests run to bursting showed fissures initiating in the central area of the expanding zone, not far from the weld zone. [^R0406]
- Balanced biaxial yield stress of DP980 from this test was normalised by the rolling-direction uniaxial yield stress, giving 1.0876. [^R0034]
- A tube bulging test gives superior data to tensile tests for tube hydroforming FEA, but tensile data remains widely used due to lack of measurement hardware. [^R0499]

# Equations
- Biaxial membrane stress at the bulge apex, with $p$ fluid pressure, $r$ radius of curvature and $t$ actual thickness: $\sigma_B = \frac{p\,r}{2t}$ [^R0055]
- Actual thickness from initial thickness $t_0$ and thickness strain $\varepsilon_3$: $t = t_0 \exp(-\varepsilon_3)$ [^R0055]
- Radial stress at the dome, with $p$ hydraulic pressure, $R$ radius of curvature and $t$ sheet thickness: $\sigma_r = \frac{p R}{2t}$ [^R0412]
- Circumferential true strain, with $d$ current mean diameter and $d_0$ initial mean diameter: $\varepsilon_\theta = \ln(d/d_0)$ [^R0406]
- Hoop stress in a thin-walled tube, with $P$ internal pressure, $d$ mean diameter and $t$ wall thickness: $\sigma_\theta = P d / (2t)$ [^R0406]
- Polar stress at the bulge pole from average uniaxial stress $\bar{\sigma}$ and average r-value $\bar{r}$, with $m$ the Hill exponent: $\bar{\sigma}_b=\frac{[2(1+\bar{r})]^{1/m}}{2}\bar{\sigma}$ [^R0455]
- Polar thickness strain from average uniaxial strain $\bar{\varepsilon}$ for balanced biaxial tension: $\bar{\varepsilon}_\theta=\frac{2}{[2(1+\bar{r})]^{1/m}}\bar{\varepsilon}$ [^R0455]

# Practical guidance
- Apply elastic, bending and pressure-reference-surface corrections when deriving hardening curves, since uncorrected results can differ with die diameter. [^R0055]
- Measure polar radius of curvature carefully, or prefer through-thickness compression testing for biaxial curves. [^R0455]
- Estimate local thickness assuming constant volume where strain varies radially. [^R0106]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [friction](/tribology/friction.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [balanced biaxial tension](/plasticity/balanced-biaxial-tension.md)
- [strain rate](/rate_temperature/strain-rate.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [m-value](/plasticity/m-value.md)
- [balanced biaxial yield stress](/plasticity/balanced-biaxial-yield-stress.md)
- [uniaxial tensile test](/testing_characterisation/uniaxial-tensile-test.md)
- [yield function](/plasticity/yield-function.md)
- [cruciform biaxial test](/testing_characterisation/cruciform-biaxial-test.md)
- [hardening curve](/hardening_microstructure/hardening-curve.md)

[^R0034]: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel (2015), p. 7
[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 9
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 69, 70, 71, 72
[^R0106]: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal (2007), p. 1
[^R0293]: Determination of Forming Limit Curves - Strain Path and Failure Analysis (2022), p. 2, 4
[^R0298]: Comparison of nonlinear strain path correction models for the FLD characterization (2025), p. 4
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 6, 8
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 18, 38
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 216
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 157
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 76, 77, 84, 93, 96
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 71, 72, 84
[^R0499]: A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing (2020), p. 14
[^R0501]: An experimental study on the comparative assessment of hydraulic bulge test analysis methods (2011), p. 1, 2, 6, 10
