---
type: Property
title: strain rate
description: Strain rate is the time derivative of strain, describing how fast deformation is applied and strongly influencing material flow, necking onset and formability.
tags:
- strain rate
- necking
- formability
- high strain rate
- tensile testing
- electrohydraulic forming
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0134
  resource: /references/R0134.md
  title: 'Book review: Plane-Strain Slip-Line Fields for Metal-Deformation Processes (Johnson, Sowerby, Venter)'
- id: R0293
  resource: /references/R0293.md
  title: Determination of Forming Limit Curves - Strain Path and Failure Analysis
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0372
  resource: /references/R0372.md
  title: Strain Hardening Behavior of Ultrafine-Grained Cu by Analyzing the Tensile Stress-Strain Curve
- id: R0420
  resource: /references/R0420.md
  title: 'Hyperplasticity: Increased forming limits at high workpiece velocity'
- id: R0422
  resource: /references/R0422.md
  title: Applications and capabilities of explosive forming
- id: R0433
  resource: /references/R0433.md
  title: Experimental characterization of sheet metal deformation during electro-hydraulic forming
- id: R0502
  resource: /references/R0502.md
  title: 'Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation'
- id: R0504
  resource: /references/R0504.md
  title: 'ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Strain rate is the time derivative of strain, expressible as a tensor, and is used to define effective strain rate. It describes how quickly deformation is applied and strongly affects material flow, so the test methods and models needed to characterise it must account for it. Its evolution in the neck is used to indicate the onset of localised necking in time-dependent methods.

# Key facts

### Definition and measurement
- Strain rate is the rate at which strain is applied during forming-limit tests and is kept constant during testing. [^R0055]
- Effective strain rate is defined analogously to effective strain by the square root of squared strain rate components with factor 2/3. [^R0317]
- Strain rate is the increase of strain measured with an extensometer in the extensometer gauge length per unit time. [^R0504]
- Estimated strain rate over the parallel length can be derived from the crosshead separation rate and the parallel length of the test piece. [^R0504]
- Strain rate over the extensometer gauge length is the preferred control variable for tensile testing speed in ISO 6892-1. [^R0504]
- In the hydraulic bulge test the constant strain rate is measured optically according to ISO 16808. [^R0293]

### Reference test rates
- Tensile and plane-strain tests on steel specimens were run at a constant strain rate of 0.400 %/s according to SEP1240. [^R0293]
- Reference tensile tests were quasistatic at room temperature with a crosshead speed of 0.48 mm/min, equal to an equivalent strain rate of 5e-4 per second. [^R0372]
- Low-rate hydraulic forming achieved strain rates of about 5 x 10^-2 1/s, while electrohydraulic forming achieved much higher rates. [^R0420]
- Strain rates reached in the high-velocity tests were not high enough to change constitutive behaviour significantly. [^R0420]

### Necking and localisation
- Time-dependent methods detect necking onset as the time at which the strain rate at the boundary of the necking zone reaches a maximum. [^R0055]
- The strain rate time derivative of an evaluation area of facets within 2 mm of the highest-strain facet can be regressed over time for published high-strength steel and 6000 aluminium results. [^R0055]
- During FLC tests the strain rate rises rapidly as material localises, reaching about 0.23 s-1 at fracture for the 200 mm blank, higher than in room temperature tension tests. [^R0502]
- Strain rate increases sharply in localised regions during tests and forming. [^R0502]

### High strain rate effects
- The high strain rates of explosive forming can improve the formability of some materials that are hard to form. [^R0422]
- High strain rates in explosive forming change hardness, strength and formability, with opposite effects for different metals. [^R0422]
- Iron and mild steel show less work hardening after dynamic deformation in the strain rate range of 10 to 1000 per second than after static deformation to equal strain. [^R0422]
- Aluminium, copper, nickel alloys and austenitic stainless steel tend to work harden more under explosive forming than at lower strain rates. [^R0422]
- The paper shows high formability gain is not controlled by strain rate alone at the rates reached. [^R0420]
- Rate-history effects at high strain rates must be modelled, and inadequate material models, especially failure models, are a more serious limitation than computational cost in impact simulation. [^R0134]
- Strain rate control is recommended in future revisions of the standard to keep test rates stable when strain rate sensitive parameters are determined. [^R0504]

### Electrohydraulic forming field values
- At 7500 V, the maximum strain rate of about 664/s occurred at an off-apex location, about 2.5 times the apex value of about 271/s. [^R0433]
- Maximum strain rates were about 207, 435 and 664/s at 5000, 6500 and 7500 V; at 5000 V all three locations had similar maxima. [^R0433]
- Strain rate can swing to negative values near the end of deformation, with minimum about -423/s at 7500 V. [^R0433]
- During electro-hydraulic forming strain rate varies strongly with location and time, reaching high values away from the dome apex. [^R0433]

# Equations
- True strain rate: $\dot\varepsilon=\frac{d\varepsilon}{dt}$, where $\varepsilon$ is true strain and $t$ is time. [^R0317]
- Local x-direction strain rate: $\dot{\varepsilon}_{xx}=\frac{d\varepsilon_{xx}}{dt}$, where $\varepsilon_{xx}$ is the Lagrangian strain component in the local x direction. [^R0433]

# Practical guidance
- Control strain rate (rather than only crosshead speed) during tensile tests when strain rate sensitive parameters are determined. [^R0504]
- Use the extensometer gauge length strain rate as the control variable for tensile testing speed in ISO 6892-1. [^R0504]

# Related concepts

- [digital image correlation](/testing_characterisation/digital-image-correlation.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [necking](/formability_failure/necking.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [split hopkinson pressure bar](/testing_characterisation/split-hopkinson-pressure-bar.md)
- [failure model](/formability_failure/failure-model.md)
- [uniaxial tensile test](/testing_characterisation/uniaxial-tensile-test.md)
- [hydraulic bulge test](/testing_characterisation/hydraulic-bulge-test.md)
- [optical strain measurement](/testing_characterisation/optical-strain-measurement.md)
- [velocity field](/process_design_simulation/velocity-field.md)
- [effective strain](/plasticity/effective-strain.md)
- [dynamic recovery](/hardening_microstructure/dynamic-recovery.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 70, 76
[^R0134]: Book review: Plane-Strain Slip-Line Fields for Metal-Deformation Processes (Johnson, Sowerby, Venter) (1982), p. 1
[^R0293]: Determination of Forming Limit Curves - Strain Path and Failure Analysis (2022), p. 4
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 79, 80
[^R0372]: Strain Hardening Behavior of Ultrafine-Grained Cu by Analyzing the Tensile Stress-Strain Curve (2008), p. 5
[^R0420]: Hyperplasticity: Increased forming limits at high workpiece velocity (1994), p. 1, 5
[^R0422]: Applications and capabilities of explosive forming (2002), p. 10, 18
[^R0433]: Experimental characterization of sheet metal deformation during electro-hydraulic forming (2011), p. 6, 9
[^R0502]: Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation (2013), p. 6
[^R0504]: ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature (2019), p. 2, 4
