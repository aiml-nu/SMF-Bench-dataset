---
type: Model
title: failure criterion
description: Mathematical rules that predict the onset of material failure in sheet forming simulations from stress, strain or damage states.
tags:
- failure
- fracture
- yield
- forming limit
- simulation
- criteria
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Failure criteria are mathematical rules that predict the onset of fracture or material failure from stress, strain or damage states in sheet forming simulations. They exist in isotropic, orthotropic and anisotropic forms, and user-defined criteria can also be entered. Their availability depends on the element type.[^R0077]

# Key facts

### Isotropic criteria
- von Mises, Tresca and Rankine criteria use a tensile strength; Rankine also requires a compressive strength.[^R0077]
- St. Venant uses ultimate tensile and compressive strains.[^R0077]
- Mohr-Coulomb and Drucker-Prager criteria can be defined by cohesion and friction angle, by tensile and compressive strengths, or by their own parameters.[^R0077]
- Mohr-Coulomb and Drucker-Prager may include an optional elliptic cap that limits compressive stress.[^R0077]

### Orthotropic criteria
- Jenkins, Azzi-Tsai-Hill, Norris, Modified Tsai-Hill, Tsai-Hill, Hoffman and Tsai-Wu criteria require tensile, compressive and shear strengths, with three components each, along the principal axes of orthotropy.[^R0077]

### User-defined criteria
- For a user-defined criterion, the failure index g(S) and safety factor sf(S) are entered as expressions.[^R0077]
- Example: replicating von Mises with 350 MPa tensile strength uses g = mises/350 MPa minus 1 and sf = 350 MPa divided by mises.[^R0077]

### Element type availability
- Mohr-Coulomb and Drucker-Prager apply only to solid mechanics.[^R0077]
- von Mises, Tresca, Rankine and St. Venant apply to solid, shell, membrane, beam and truss elements.[^R0077]

### Draw-bending and limiting strain
- Stress-based and strain-based failure criteria for plane-strain draw-bending are obtained from FE and analytical procedures and plotted against R/t.[^R0055]
- A limiting membrane strain fit as a function of R/t, with two material parameters, can be used to post-process FE results. Failure is predicted when the membrane strain exceeds the limit.[^R0055]

# Equations
- Limiting membrane strain versus bend ratio: $\varepsilon_s=\varepsilon_s^0\left[\left(\frac{R}{t}\right)/\left(\frac{R}{t}\right)_{max}\right]^{S}$, where $\varepsilon_s$ is the limiting membrane strain, $R/t$ is the bend ratio, $(R/t)_{max}$ is the maximum bend ratio, $S$ is a shape parameter and $\varepsilon_s^0$ is the limit at $R_{max}$.[^R0055]
- Failure index for a linear criterion: $FI = \frac{\text{computed value}}{\text{limit}}$, where $FI<1$ means the criterion is fulfilled.[^R0077]
- Safety factor for a linear criterion: $SF = \frac{1}{FI}$, where $FI$ is the failure index.[^R0077]
- Margin of safety: $MoS = SF - 1$, positive when the criterion is fulfilled.[^R0077]

# Practical guidance
- Select the criterion according to element type, since Mohr-Coulomb and Drucker-Prager are restricted to solid mechanics.[^R0077]
- For orthotropic criteria, provide strengths along the principal axes of orthotropy.[^R0077]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [shear fracture](/formability_failure/shear-fracture.md)
- [ductile damage model](/formability_failure/ductile-damage-model.md)
- [safety factor](/plasticity/safety-factor.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 107, 108
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 483, 484, 485, 486
