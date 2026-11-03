---
type: Test Method
title: biaxial tensile test
description: A biaxial tensile test loads sheet specimens, typically cruciform, in two perpendicular directions to map the yield locus and study yield onset, localization and failure under biaxial stress.
tags:
- biaxial tensile test
- cruciform specimen
- yield locus
- sheet metal
- biaxial stress
- yield onset
sources:
- id: R0033
  resource: /references/R0033.md
  title: 'Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review'
- id: R0041
  resource: /references/R0041.md
  title: Recent Anisotropic Yield Criteria for Sheet Metals
- id: R0045
  resource: /references/R0045.md
  title: Study of Anisotropic Behavior in Sheet Metal Forming
- id: R0054
  resource: /references/R0054.md
  title: Failure analysis based on microvoid growth for sheet metal during uniaxial and biaxial tensile tests
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The biaxial tensile test loads sheet specimens in two perpendicular (orthogonal) directions, most commonly using a cruciform specimen, to measure yielding under biaxial stress states. It is used to determine the yield locus and the plastic yield onset, and to study localization and failure. Biaxial stress is present in many sheet forming processes such as bulge test, stretch test and tube hydroforming[^R0054][^R0041].

# Key facts

### Specimen geometry
- There is no standard cruciform specimen geometry, which makes results from different investigators hard to compare[^R0054].
- One cruciform specimen was laser cut and then CNC turned to reduce gauge thickness to 1 mm from a 4 mm mild steel sheet[^R0054][^R0054].
- Specimens were oriented at 0 and 45 degrees to the rolling direction to account for sheet anisotropy[^R0054].
- Geometry is optimised to give a homogeneous stress zone and large strain before notch instability[^R0041].
- Using the nominal cross section from the workshop drawing gives accurate yield loci for materials without pre-straining[^R0041].

### Loading and stress ratios
- Varying the longitudinal and transverse forces gives any point of the yield locus in the biaxial tensile range[^R0041].
- Yield limits were measured at seven stress ratios 1:0, 4:1, 2:1, 1:1, 1:2, 1:4 and 0:1 in the first quadrant[^R0041].
- Loading ratios from 4:0 to 0:4 were used, and each set was repeated three times[^R0045].
- Tests were run under load control because yield criteria are expressed in stress[^R0045].

### Test system and measurement
- The cruciform biaxial test system had tensile speeds of 0.6 to 6 mm/min, force transducer accuracy of 2 percent or better, chuck stroke up to 400 mm and operating temperature from -10 to 50 degrees C[^R0045].
- Strain was measured with extensometers on both specimen surfaces; calibration errors were below 1 percent[^R0045].
- Yield onset can be monitored by temperature measurement; in circular aluminium bulge specimens of 1.2 mm thickness, temperature rose sharply during plastic flow[^R0033].
- Plastic flow can also be detected by digital image correlation (DIC)[^R0033].

# Practical guidance
- Use the nominal cross section from the workshop drawing when the material has no pre-straining, to obtain accurate yield loci[^R0041].
- Run tests under load control when yield criteria are expressed in stress[^R0045].
- Because no standard cruciform geometry exists, report specimen geometry fully when comparing results across investigators[^R0054].

# Related concepts

- [cruciform specimen](/testing_characterisation/cruciform-specimen.md)
- [yield locus](/plasticity/yield-locus.md)
- [anisotropy](/plasticity/anisotropy.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [sallat temperature method](/testing_characterisation/sallat-temperature-method.md)
- [yield function](/plasticity/yield-function.md)
- [necking](/formability_failure/necking.md)

[^R0033]: Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review (2016), p. 3
[^R0041]: Recent Anisotropic Yield Criteria for Sheet Metals (2002), p. 6, 7
[^R0045]: Study of Anisotropic Behavior in Sheet Metal Forming (2024), p. 5, 6
[^R0054]: Failure analysis based on microvoid growth for sheet metal during uniaxial and biaxial tensile tests (2013), p. 3, 4, 11
