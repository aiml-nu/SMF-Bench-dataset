---
type: Test Method
title: marciniak test
description: The Marciniak test is an in-plane stretching test using a flat-bottom punch and an intermediary carrier blank with a central hole, used to obtain forming limits over different strain paths.
tags:
- forming limit
- marciniak test
- sheet metal
- stretching test
- strain path
- friction
aliases:
- Marciniak test
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0060
  resource: /references/R0060.md
  title: Sheet failure prediction during forming of advanced high strength steels
- id: R0090
  resource: /references/R0090.md
  title: Compensation of Springback Deformation in Sheet Metal Forming Analysis
- id: R0106
  resource: /references/R0106.md
  title: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal
- id: R0120
  resource: /references/R0120.md
  title: A sheet metal necking formability diagram for nonlinear strain paths
- id: R0283
  resource: /references/R0283.md
  title: 'Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling'
- id: R0293
  resource: /references/R0293.md
  title: Determination of Forming Limit Curves - Strain Path and Failure Analysis
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0507
  resource: /references/R0507.md
  title: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Marciniak test is an in-plane stretching test in which a flat-bottom punch deforms a sheet, usually backed by a carrier blank with a central hole, until failure occurs in the flat region. It is an alternative experimental method for determining the forming limit curve, usually applied to aluminium. Strain paths are set by the punch and specimen geometry.[^R0055][^R0090][^R0407][^R0283]

# Key facts

### Test setup and carrier blank
- The test uses a flat punch with a central hollow and provides in-plane straining that reduces friction effects.[^R0055]
- A carrier blank of the same material and thickness as the specimen is placed between sheet and punch to distribute strain and prevent premature localization.[^R0283]
- An auxiliary sheet with a hole prevents failure at the punch edge, so failure occurs in the flat part of the sheet.[^R0407]
- The carrier blank in one study had a central 33 mm hole.[^R0055]
- Specimens may be machined with non-uniform thickness (0.8 mm central zone, 1.5 mm adjacent zone, 2.0 mm clamping zone) so that maximum strain occurs centrally and punch friction is avoided.[^R0507]

### Strain paths
- The test can produce strain states from uniaxial tension (ratio of principal strains -0.5) through plane strain (0) to balanced biaxial tension (1).[^R0106]
- The strain mode is set by punch bottom geometry (circular, elliptical or rectangular) in the original test.[^R0407]
- Strain paths were varied by changing specimen width from 10 to 100 mm in one study.[^R0507]
- Specimens with curvature were examined with tensile and hydraulic bulge tests to study the effect of curvature on strain paths.[^R0293]

### Friction and stress state
- There is no frictional contact in the region where measurements are made, so friction effects in the gauge zone are avoided.[^R0106]
- Through-thickness stress is small enough to be neglected, so the central region is in plane stress.[^R0507]

### Comparison with other tests
- The Marciniak test deforms cut-out blanks with a flat punch, while the Nakazima test uses a spherical punch.[^R0120]
- ISO 12004 standardises FLC determination using Nakazima (100 mm hemispherical punch) and Marciniak (100 mm cylindrical punch) tests.[^R0407]
- The test is often used together with the Nakajima test to determine forming limits over different strain paths.[^R0090]

### Applicability and limits
- Marciniak tests are limited to sheets up to 2 mm thick.[^R0055]
- Usually applied to aluminium.[^R0090]

### Reported tooling and examples
- Marciniak tooling with a 100 mm diameter flat-topped punch was used with 200 kN clamp load, Teflon sheet and mineral oil lubrication for pre-straining.[^R0283]
- Pre-strain levels of 25%, 50%, 75% and 95% of effective failure strain were imposed and checked by DIC.[^R0283]
- Tests on 0.7 mm DX54-D samples with widths of 60 to 220 mm were reported.[^R0055]
- An AA5182-O sheet (1.0 mm thick) cut into 381 mm squares was loaded at 0.5 mm/s between hold points, with 1010 steel washers having a 76.2 mm centre hole.[^R0106]
- A punch of 40 mm diameter with a 43.8 mm die diameter was used in one study.[^R0507]
- Two octagonal blanks with a 51 mm centre hole were stretched, clamped by a 214 mm diameter drawbead to prevent drawing-in, using a 134 mm outer diameter punch with a 90 mm centre hole.[^R0120]
- Marciniak tests on TRIP800 were simulated in ABAQUS/Explicit and the simulated strain paths matched experiments.[^R0060]

# Practical guidance
- Use a carrier blank of the same material and thickness as the specimen to distribute strain and prevent premature localization.[^R0283]
- Use an auxiliary sheet with a hole so that failure occurs in the flat region rather than at the punch edge.[^R0407]
- Machine a non-uniform thickness profile so that maximum strain occurs centrally and punch friction is avoided.[^R0507]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [nakajima test](/testing_characterisation/nakazima-test.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [strain path](/formability_failure/strain-path.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [balanced biaxial tension](/plasticity/balanced-biaxial-tension.md)
- [plane strain](/plasticity/plane-strain.md)
- [x-ray diffraction stress measurement](/testing_characterisation/x-ray-diffraction-stress-measurement.md)
- [circle grid analysis](/testing_characterisation/circle-grid-analysis.md)
- [strain path change](/hardening_microstructure/strain-path-change.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 70
[^R0060]: Sheet failure prediction during forming of advanced high strength steels (2012), p. 4, 5
[^R0090]: Compensation of Springback Deformation in Sheet Metal Forming Analysis (2012), p. 6
[^R0106]: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal (2007), p. 2
[^R0120]: A sheet metal necking formability diagram for nonlinear strain paths (2019), p. 4, 10
[^R0283]: Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling (2022), p. 2
[^R0293]: Determination of Forming Limit Curves - Strain Path and Failure Analysis (2022), p. 2
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 214
[^R0507]: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria (2021), p. 2, 3
