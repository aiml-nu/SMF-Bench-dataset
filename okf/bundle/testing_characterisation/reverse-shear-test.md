---
type: Test Method
title: reverse shear test
description: Sequential shear test in which the loading direction is reversed after prestraining, used to characterise Bauschinger-type transient hardening and identify kinematic hardening parameters in sheet metal.
tags:
- shear test
- bauschinger effect
- reverse loading
- transient hardening
- kinematic hardening
- sheet metal
sources:
- id: R0277
  resource: /references/R0277.md
  title: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
- id: R0294
  resource: /references/R0294.md
  title: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A reverse shear test is a two-sequence shear experiment in which a sheet specimen is prestrained in shear and then loaded in the reversed direction. It is used to characterise Bauschinger-type and transient hardening behaviour after a strain-path change in sheet metal [^R0288][^R0277]. The test is also used to identify non-isotropic (kinematic) parameters of hardening models [^R0277].

# Key facts

### Test design
- Reverse shear tests use shear pre-strains of 0.1 to 0.3 and cumulated shear strains up to 1 on DP600; simple shear reaches shear strains up to 0.7 [^R0294].
- Shear tests allow large pre-strains (up to about 30% in shear) followed by about 50% subsequent shear strain, covering the strain range of sheet forming [^R0288].
- Two-sequence reverse shear tests with different levels of shear pre-strain are used for parameter identification [^R0277].
- Reverse shear experiments were performed after 10% and 30% prestrain [^R0277].

### Use in model identification
- Reverse shear tests with 10% and 30% prestrain, together with simple shear monotonic curves, were used to identify the Teodosiu-Hu model parameters [^R0277].
- Identifying parameters from monotonic and reverse shear curves simultaneously gave excellent prediction of transient hardening behaviour [^R0277].
- In the self-compensated Teodosiu model identification, reverse shear experiments were used to identify only the parameters not belonging to the isotropic hardening part [^R0277].
- Two reverse shear experiments were used to validate identified hardening parameters, with accuracy similar to the reference fit [^R0277].

### Context and applications
- Sequential reverse shear tests on DP600 steel complement monotonic tensile and simple shear tests [^R0277].
- Reverse shear tests represent the unbending sequence in strip drawing and help interpret differences in predicted springback between hardening models [^R0288].
- DP600 showed very weak anisotropy, with Lankford-type coefficients of 0.85, 0.80 and 1.0 in rolling, transverse and diagonal directions [^R0294].

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [parameter identification](/testing_characterisation/parameter-identification.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [monotonic loading](/testing_characterisation/monotonic-loading.md)
- [parameter identification of hardening models](/testing_characterisation/parameter-identification-of-hardening-models.md)
- [monotonic simple shear test](/testing_characterisation/monotonic-simple-shear-test.md)
- [strain path change](/hardening_microstructure/strain-path-change.md)
- [teodosiu-hu model](/hardening_microstructure/teodosiu-hu-model.md)
- [isotropic hardening parameter decoupling](/hardening_microstructure/isotropic-hardening-parameter-decoupling.md)
- [hardening parameter identification](/testing_characterisation/hardening-parameter-identification.md)
- [hardening stagnation](/hardening_microstructure/hardening-stagnation.md)

[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 2, 4, 5, 6, 7
[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 15, 19
[^R0294]: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading (2021), p. 3
