---
type: Model
title: chaboche model
description: Nonlinear combined isotropic-kinematic cyclic plasticity model, with Armstrong-Frederick kinematic and Voce isotropic laws, used in finite element analysis of low-cycle and springback behaviour.
tags:
- cyclic plasticity
- kinematic hardening
- back stress
- finite element
- springback
- low-cycle fatigue
sources:
- id: R0099
  resource: /references/R0099.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (project description)
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Chaboche model is a cyclic plasticity constitutive model that combines isotropic and kinematic hardening. It is used with finite element analysis to represent low-cycle material behaviour [^R0099][^R0364]. The classical form combines an Armstrong-Frederick kinematic law with a Voce isotropic law and is widely available in commercial FE codes [^R0288]. The model is obtained from the Teodosiu-Hu model by setting some material parameters to zero [^R0288].

# Key facts

### Formulation
- The classical Chaboche model uses separate isotropic saturation stress and kinematic saturation parameters [^R0288].
- The classical Chaboche model combines Armstrong-Frederick kinematic hardening with Voce isotropic hardening and is used as the reference model in one study [^R0288].
- The model combines linear and nonlinear kinematic hardening terms, with parameters C1 and gamma1 [^R0364].

### Parameter identification
- Chaboche parameters (C1, gamma1) were identified by gradient-based optimisation fitted to stress-strain data from the elastic limit up to 2% true total strain for tensile tests T03 and T05 [^R0364].
- Parameters were also estimated cycle by cycle from fatigue test data for ET-F17 and EN-F18 specimens [^R0364].
- Back stress for each cycle was estimated using either the cyclic 0.05% offset yield limit stress or the cyclic elastic limit stress as the reference stress [^R0364].
- Convergence of incremental parameter estimates was tracked by plotting the L2 norm of the incremental parameter change against iteration or fatigue cycle [^R0364].

### Application and performance
- The classical model was implemented as a user material subroutine and compared with Abaqus built-in results on the strip drawing and springback problem [^R0288].
- The classical model overestimates the stresses after stress reversal compared with a microstructural model over a wide range of strain following reversal [^R0288].
- This overestimation leads to overestimated springback for the mild steel sharp geometry [^R0288].
- Parameters for mild steel and dual phase steel are listed in a table of hardening parameters [^R0288].

# Equations
- Back stress evolution is described by a combination of linear and nonlinear kinematic terms with parameters $C_1$ (kinematic hardening modulus) and $\gamma_1$ (dynamic recovery parameter) [^R0364].

# Practical guidance
- Identify C1 and gamma1 from stress-strain or fatigue hysteresis data, using a reference yield limit (elastic limit or 0.05% offset yield limit) to define the cyclic back stress [^R0364].

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [back stress](/hardening_microstructure/back-stress.md)
- [cyclic hardening](/hardening_microstructure/cyclic-hardening.md)
- [low cycle fatigue](/formability_failure/low-cycle-fatigue.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [teodosiu microstructural model](/hardening_microstructure/teodosiu-microstructural-model.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [teodosiu-hu model](/hardening_microstructure/teodosiu-hu-model.md)
- [springback](/springback_residual/springback.md)
- [fatigue testing](/testing_characterisation/fatigue-testing.md)
- [cyclic softening](/hardening_microstructure/cyclic-softening.md)

[^R0099]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (project description) (2020), p. 1
[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 4, 8, 19, 20, 41, 44, 45
[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 193, 194, 195, 203, 204, 205, 206, 207, 208, 215, 216, 217, 218, 291, 292, 293, 302, 303, 304, 305, 306, 307, 308, 309, 310, 311
