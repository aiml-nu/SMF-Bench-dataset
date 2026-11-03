---
type: Model
title: constitutive model
description: Mathematical models of flow stress, yield criteria and hardening used in sheet metal forming simulations, whose choice strongly affects predicted wrinkling and punch force.
tags:
- constitutive model
- yield criterion
- hardening
- wrinkling
- deep drawing
- flow stress
sources:
- id: R0072
  resource: /references/R0072.md
  title: 'Supplemental Material: Extraction of Equivalent Stress Versus Equivalent Plastic Strain Curve of Necking Material in Tensile Test Without Assuming Constitutive Model'
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A constitutive model is the mathematical description of sheet metal plastic flow and hardening used in simulation, combining a yield criterion with a hardening rule or assuming a flow stress versus strain relation. Its choice strongly affects predicted punch force and side-wall wrinkling in deep drawing. Several such models have been proposed for numerical simulation of plastic deformation. [^R0385][^R0072]

# Key facts

### Models compared for side-wall wrinkling
- Compared models combine the CPB06ex2, Hill'48, BBC2008-8p and BBC2008-16p yield criteria with isotropic hardening, and the von Mises criterion with kinematic, isotropic and combined hardening. [^R0385]
- CPB06ex2, BBC2008-8p and BBC2008-16p yield functions were implemented in ABAQUS through developed user material subroutines, while Hill'48 and von Mises models were already available in the program. [^R0385]

### Performance
- The choice of model changed the predicted wrinkle count and profile. [^R0385]
- Among the compared models, the CPB06ex2 model gave the closest punch force variation, the most accurate side-wall wrinkling profile, and considerably better agreement with experimental wrinkling profiles than the other models studied. [^R0385]
- Von Mises with kinematic hardening did not give reasonable side-wall wrinkling predictions, while von Mises with isotropic, kinematic and combined hardening gave punch force close to experiment. [^R0385]
- The BBC2008-8p and BBC2008-16p formulations estimated wrinkling profiles more accurately than von Mises with isotropic and combined hardening in the transverse and rolling directions. [^R0385]
- The two BBC2008 versions underestimated the punch force variation but gave wrinkling profiles very similar to experiments in the rolling and transverse directions. [^R0385]

### Calibration and post-necking behaviour
- The Hollomon model was used to pre-calibrate the pre-necking curve and build a reference curve for post-necking extrapolation. [^R0072]
- Assuming an inappropriate constitutive model, such as the Ludwik model, was identified as a plausible source of discrepancy between simulated and measured force-time curves after necking. [^R0072]
- Inverse methods that assume a flow stress model can give biased flow curves if the model is wrong. [^R0385][^R0072]

# Equations
- Hollomon hardening law: $\bar{\sigma}=K\bar{\varepsilon}^{N}$, where $\bar{\sigma}$ is the equivalent stress, $\bar{\varepsilon}$ is the equivalent plastic strain, $K$ is the strength coefficient and $N$ is the strain hardening exponent. [^R0072]

# Practical guidance
- Select the constitutive model carefully, since it strongly influences predicted wrinkling and punch force; in the compared study the CPB06ex2 model performed best for side-wall wrinkling. [^R0385]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [side-wall wrinkling](/quality_defects/wall-wrinkling.md)
- [inverse method](/testing_characterisation/inverse-method.md)
- [equivalent-plastic stress strain curve](/hardening_microstructure/equivalent-plastic-stress-strain-curve.md)
- [hardening](/hardening_microstructure/hardening.md)
- [punch force](/process_design_simulation/punch-force.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [wrinkling](/quality_defects/wrinkling.md)

[^R0072]: Supplemental Material: Extraction of Equivalent Stress Versus Equivalent Plastic Strain Curve of Necking Material in Tensile Test Without Assuming Constitutive Model (2024), p. 4, 10
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 1, 2, 7, 10, 11
