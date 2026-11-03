---
type: Test Method
title: biaxial tension test
description: Biaxial tension test applies in-plane tensile loads in two perpendicular directions to a sheet specimen (hydraulic bulge or cruciform) to characterise yield and hardening under complex stress states.
tags:
- biaxial tension
- sheet testing
- cruciform specimen
- hydraulic bulge
- yield locus
- flow curve
aliases:
- balanced biaxial tension test
sources:
- id: R0046
  resource: /references/R0046.md
  title: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule
- id: R0099
  resource: /references/R0099.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (project description)
- id: R0286
  resource: /references/R0286.md
  title: 'Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework'
- id: R0296
  resource: /references/R0296.md
  title: Investigation of a stress based failure criterion for sheet metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The biaxial tension test applies in-plane tensile stresses to a sheet or plate specimen in two perpendicular directions, either in a fixed ratio or with independent loads on each axis. It is used to probe complex stress states and to obtain yield loci and hardening data. Hydraulic bulge and cruciform specimens are the two main configurations described in the notes.

# Key facts

### Test configurations and purpose
- Hydraulic bulge test gives the equibiaxial yield stress and is used to calibrate yield functions [^R0046][^R0099]
- Cruciform specimen test applies independent loads on two axes to characterise materials under complex stress states [^R0099][^R0296]
- Biaxial stresses are applied in fixed ratio parallel to the orthotropic axes [^R0286]
- Equibiaxial tension is the only test data directly needed; other stress states are accounted for by the framework [^R0286]

### Measurement
- Dome height tests cannot directly measure the applied stress, whereas a biaxial device with in-line load cells can infer stress from measured loads [^R0296]
- Required test data are the equibiaxial stress-strain response and the work-hardening relation [^R0286]

### Specimen and loading details
- Slots of 60 mm length and 2 mm width (seven slots) in the cruciform arms made the test-region stress most uniform in the FE study [^R0296]
- A position-controlled master-slave hydraulic loading scheme with PID control keeps equal force and synchronous motion on each axis [^R0296]
- Niobium hydraulic bulge tests were run at a constant true thickness strain rate of 0.005/s [^R0046]

### Use in validation
- One source states the cruciform test measures stresses at failure directly and is needed to validate the stress-based FLC [^R0099]

# Equations
- $\sigma_1, \sigma_2$: in-plane tensile stresses along the two perpendicular axes, applied in fixed ratio in the biaxial test [^R0286]

# Practical guidance
- Use a biaxial device with in-line load cells rather than dome height measurement when the applied stress must be inferred directly [^R0296]
- Use a position-controlled master-slave hydraulic scheme with PID control to keep equal force and synchronous motion on each axis [^R0296]
- Use slots of 60 mm length and 2 mm width (seven slots) in cruciform arms to make the test-region stress most uniform [^R0296]

# Related concepts

- [cruciform specimen](/testing_characterisation/cruciform-specimen.md)
- [yield function](/plasticity/yield-function.md)
- [hydraulic bulge test](/testing_characterisation/hydraulic-bulge-test.md)
- [yield surface](/plasticity/yield-surface.md)
- [yield locus](/plasticity/yield-locus.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [strain path](/formability_failure/strain-path.md)
- [stress based forming limit diagram](/formability_failure/stress-based-forming-limit-diagram.md)

[^R0046]: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule (2019), p. 6
[^R0099]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (project description) (2020), p. 1
[^R0286]: Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework (1992), p. 1, 4, 5
[^R0296]: Investigation of a stress based failure criterion for sheet metal (2008), p. 2, 42, 45, 46, 48, 49
