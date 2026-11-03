---
type: Test Method
title: nakajima test
description: The Nakajima (Nakazima) test is a hemispherical punch stretch test in which specimens of varying width produce strain paths from uniaxial to biaxial tension, used to determine experimental forming limit curves.
tags:
- forming limit curve
- nakajima test
- stretch forming
- strain path
- forming limit diagram
- sheet metal testing
aliases:
- Nakajima test
- Nakazima test
- nakazima test
sources:
- id: R0034
  resource: /references/R0034.md
  title: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0058
  resource: /references/R0058.md
  title: Numerical analysis of failure in sheet metal forming with experimental validation
- id: R0060
  resource: /references/R0060.md
  title: Sheet failure prediction during forming of advanced high strength steels
- id: R0090
  resource: /references/R0090.md
  title: Compensation of Springback Deformation in Sheet Metal Forming Analysis
- id: R0120
  resource: /references/R0120.md
  title: A sheet metal necking formability diagram for nonlinear strain paths
- id: R0293
  resource: /references/R0293.md
  title: Determination of Forming Limit Curves - Strain Path and Failure Analysis
- id: R0298
  resource: /references/R0298.md
  title: Comparison of nonlinear strain path correction models for the FLD characterization
- id: R0323
  resource: /references/R0323.md
  title: Comparison between incremental deformation theory and flow rule to simulate sheet-metal forming processes
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0431
  resource: /references/R0431.md
  title: A review on hot stamping
- id: R0499
  resource: /references/R0499.md
  title: 'A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing'
- id: R0503
  resource: /references/R0503.md
  title: Time Dependent FLC Determination — Comparison of Different Algorithms to Detect the Onset of Unstable Necking before Fracture
- id: R0507
  resource: /references/R0507.md
  title: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Nakajima (Nakazima) test is a stretch-forming test in which a hemispherical punch deforms a clamped sheet specimen until fracture. Varying the specimen width changes the strain path from uniaxial to biaxial tension. It is one of the standard methods of ISO 12004-2 for determining forming limit curves, with strains measured optically [^R0293][^R0055][^R0407][^R0503].

# Key facts

### Test setup and specimen geometry
- A large hemispherical punch (about 100 mm diameter) deforms the clamped specimen until failure, and is the most widespread method for determining the FLD [^R0407][^R0055][^R0293].
- Specimen width (parallel shaft width) sets the strain path; S030 corresponds to the uniaxial strain area (30 mm), and other geometries include S110 and S245 [^R0293][^R0407].
- Blank middle widths of 15, 45 and 100 mm correspond approximately to uniaxial, plane and biaxial tension in simulations [^R0055].
- One reported setup clamped the blank with 200 kN between die and blank holder and moved the punch at 90 mm/min until fracture [^R0055].
- One reported test used nine blanks of 190 mm length and 1.5 mm thickness with web widths from 20 to 160 mm and 2 mm electrochemically etched grids [^R0055].
- An AA5086 test used a 44.45 mm punch, a 49 mm die, deep drawing ribs of 6 mm radius and seven specimen widths [^R0507].
- Circular specimens with lateral notches (Hasek) removed the wrinkling problem of wide Nakazima specimens [^R0407].

### Strain paths and pre-stretching
- Strain paths show a pronounced initial pre-stretching into the biaxial region before becoming nearly linear up to the onset of necking [^R0293].
- The initial pre-stretching is caused by punch geometry and clamping, and does not occur in uniaxial tensile tests [^R0293].
- Nakajima specimens undergo pre-stretching that shifts uniaxial and plane-strain points to the right compared with the alternative method [^R0293].
- Tooling influences the strain path, making it nonlinear, so the measured forming limit curve is affected by strain path [^R0298].
- Punch-sheet friction, bending over the bulged punch and biaxial pre-stretching distort the strain path; the standard recommends correcting nonlinear deformation, curvature and contact pressure [^R0293].
- Lubrication and specimen width set the strain mode, and the largest strain is not necessarily at the punch apex [^R0407].

### Necking and fracture behaviour
- After the onset of necking, major strain increases sharply while minor strain decreases, due to weaker transverse necking in the Nakajima setup [^R0293].
- In the biaxial area, failure lies clearly above the onset of necking in the major strain direction, attributed to friction and greater bulge curvature [^R0293].
- The plane-strain S110 specimen showed a major strain difference of 0.163 between onset of necking and failure, versus 0.020 for the alternative method [^R0293].
- Failure in the plane-strain test is only centrally located and easy to detect if boundary conditions are carefully controlled [^R0293].
- In simulations, fracture is taken as the element where the damage variable reaches 1, and such elements are deleted [^R0055].
- Forming limit instant was identified visually from video 0.1 s before cracking, instead of the standard evaluation method [^R0055].
- Time-dependent evaluation uses an adaptive number of images and a correlation coefficient to find the critical time, making the result independent of the set-up [^R0055].

### Measurement and evaluation
- Strains are measured with optical instruments, grids or digital image correlation, and photogrammetry gives major and minor strains [^R0055][^R0120][^R0499].
- Real-time optical measurement at sampling frequencies up to about 60 Hz allows time-history evaluation at acceptable cost [^R0503].
- Local strains were measured with the AutoGrid optical system until fracture [^R0034].
- The test is time and cost consuming and its measurements introduce errors [^R0055].
- Nakajima strain paths are used as a source of strain path histories to compare with tensile, notched tensile and HBT tests [^R0293].

### Specimen orientation and sheet thickness
- The specimen geometry is designed according to the weakest rolling direction so that the curve reflects the onset of necking [^R0293].
- Tests on sheets up to 4 mm thick are possible [^R0055].
- With thick sheets, punch curvature may question the plane stress hypothesis [^R0298].

### Friction and lubrication
- A tribological stack of thin polymer, thin PTFE sheet and grease reduces friction and promotes necking at the top of the punch; excessive friction causes off-centre necking that invalidates the test [^R0055].
- A rubber disc is commonly used to make the neck form at the punch apex, although ISO 12004 does not describe it [^R0407].

### Other applications and variants
- Notched specimens (S030 and S110 geometries) pre-stretch the sheet into the biaxial area and reach higher minor strain values than Nakajima tests [^R0293].
- Nakajima tests on TRIP800 were compared with ABAQUS/Explicit simulations [^R0060].
- Nine specimens with web widths of 20 to 160 mm were used to produce in-plane strain paths for DP600 failure calibration [^R0055].
- Heating cartridges must be built into the punch, die and blank holder in modified Nakajima tests to control temperature [^R0431].
- Incremental deformation theory reduced CPU time by 13.3% for the Nakazima test, with max stress and thickness differing by less than 1% [^R0323].

# Practical guidance
- Control friction with a tribological stack of thin polymer, thin PTFE sheet and grease so necking occurs at the punch top; excessive friction invalidates the test [^R0055].
- Carefully control boundary conditions so that plane-strain failure is centrally located [^R0293].
- Correct nonlinear deformation, curvature and contact pressure effects as recommended by the standard [^R0293].

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [strain path](/formability_failure/strain-path.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [marciniak test](/testing_characterisation/marciniak-test.md)
- [friction](/tribology/friction.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [necking](/formability_failure/necking.md)
- [forming limit diagram at fracture](/formability_failure/forming-limit-diagram-at-fracture.md)
- [damage variable](/formability_failure/damage-variable.md)
- [localized necking](/formability_failure/localized-necking.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [ductile failure criterion](/formability_failure/ductile-failure-criterion.md)

[^R0034]: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel (2015), p. 3
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 9, 15, 46, 69, 126, 133, 145
[^R0060]: Sheet failure prediction during forming of advanced high strength steels (2012), p. 4
[^R0120]: A sheet metal necking formability diagram for nonlinear strain paths (2019), p. 4
[^R0293]: Determination of Forming Limit Curves - Strain Path and Failure Analysis (2022), p. 1, 2, 3, 4, 5, 6, 7
[^R0298]: Comparison of nonlinear strain path correction models for the FLD characterization (2025), p. 1, 2, 4
[^R0323]: Comparison between incremental deformation theory and flow rule to simulate sheet-metal forming processes (2012), p. 14, 15, 17
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 213, 214
[^R0431]: A review on hot stamping (2010), p. 9
[^R0499]: A state of the art review of hydroforming technology: Its applications, research areas, history, and future in manufacturing (2020), p. 12
[^R0503]: Time Dependent FLC Determination — Comparison of Different Algorithms to Detect the Onset of Unstable Necking before Fracture (2013), p. 1, 2
[^R0507]: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria (2021), p. 2, 9
