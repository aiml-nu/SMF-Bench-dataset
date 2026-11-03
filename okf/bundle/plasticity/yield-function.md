---
type: Model
title: yield function
description: A yield function is the mathematical criterion that defines the stress states at which a sheet metal begins to deform plastically, and it is central to the accuracy of sheet forming simulations.
tags:
- yield criterion
- anisotropy
- plasticity
- sheet forming
- fea
- yield locus
sources:
- id: R0045
  resource: /references/R0045.md
  title: Study of Anisotropic Behavior in Sheet Metal Forming
- id: R0047
  resource: /references/R0047.md
  title: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity
- id: R0048
  resource: /references/R0048.md
  title: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A yield function is a scalar function that defines the elastic limit in stress space, i.e. the stress combinations at which a sheet material starts to yield. It describes the yield locus of the sheet and governs its plastic behaviour during sheet forming. Anisotropic forms (Hill, Hosford, Barlat) describe direction-dependent yielding. Its choice strongly affects the accuracy of finite element simulations.

# Key facts

### Common yield functions
- Hill48 is widely used in engineering and is simple with easily identified parameters, but it predicts some metals inaccurately and gives abnormal results for some aluminium alloys because of its low flexibility. [^R0045]
- Hosford's 1972 yield function describes cubic materials accurately but omits shear stress, which is inconvenient for engineering use. [^R0045]
- Yld2004-18p is highly flexible and can predict six and eight ears in deep drawing, which many other functions cannot, but its formula is complicated and needs many experiments to fit its parameters. [^R0045]
- Yld2000-2d is a plane stress anisotropic yield function with high accuracy, especially for aluminium alloys; general FE software such as ABAQUS requires user subroutines to implement it. [^R0045]
- When all eight anisotropy parameters of Yld2000-2d equal 1, the function reduces to the isotropic yield function. [^R0045]
- For a cold rolled IF steel, Yld2000-2d with exponent M = 6 best matched measured contours of plastic work and plastic strain rate directions up to an equivalent plastic strain of 0.15. [^R0055]
- The test material showed differential work hardening, meaning the shape of the work contours changed with equivalent plastic strain. [^R0055]

### Role in simulation
- The yield function governs the plastic deformation of a sheet during forming and determines the elastic and plastic states under various stress ratios, making it an important factor in FEA of sheet forming. [^R0047]
- Accurate FEA of sheet forming requires accurate descriptions of work hardening, the yield criterion and the flow rule. [^R0047]

### Stress versus deformation anisotropy
- Identifying the yield function from directional yield stresses alone captures stress anisotropy, while the plastic potential identified from R-values captures deformation anisotropy. [^R0048]
- In hole expansion, stress anisotropy (yield function selection) controlled the shape of thickness strain distributions, while plastic potential selection was needed to obtain correct circumferential strain trends. [^R0048]

### Implementation (BBC2008-8p, BBC2008-16p, CPB06ex2)
- The BBC2008-8p, BBC2008-16p and CPB06ex2 yield functions were implemented in ABAQUS/Explicit using the user material subroutine VUMAT. [^R0385]
- The yield surface is written as an effective yield stress function of the effective plastic strain, and the elastic response is governed by the fourth-order elasticity tensor. [^R0385]
- Stress is computed with a return mapping algorithm: the trial elastic stress is checked against the current yield stress, and plastic correction is applied only if the trial stress exceeds it. [^R0385]
- Previous studies that implemented yield functions with return mapping reported that the algorithm gives reasonable results. [^R0385]

# Equations
- $\bar{\sigma}=\sigma_Y(\bar{\varepsilon}^p)$, the effective yield stress as a function of effective plastic strain (hardening law), with yield surface $F(\sigma)=\bar{\sigma}-\sigma_Y(\varepsilon_p)=0$, where $\bar{\sigma}$ is the effective stress, $\sigma_Y$ the current yield stress and $\bar{\varepsilon}^p$ the effective plastic strain. [^R0385]
- $\dot{\varepsilon}^p=\dot{\lambda}\frac{\partial F}{\partial \sigma}$, the normality-rule plastic strain increment, where $\dot{\lambda}$ is the plastic multiplier and $\partial F/\partial\sigma$ the yield surface normal. [^R0385]
- $\dot{\sigma}=C^e:(\dot{\varepsilon}-\dot{\varepsilon}^p)$, the elastic stress-strain relation, where $C^e$ is the fourth-order elasticity tensor. [^R0385]

# Practical guidance
- Select the yield function according to the material: Hill48 is simple but may be inaccurate for some metals and aluminium alloys, whereas Yld2000-2d offers higher accuracy for aluminium alloys. [^R0045]
- Identify the yield function from directional yield stresses to capture stress anisotropy, and treat the plastic potential separately (from R-values) to capture deformation anisotropy. [^R0048]

# Related concepts

- [anisotropy](/plasticity/anisotropy.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [Hill48 yield function](/plasticity/hill48-yield-function.md)
- [Yld2000-2d](/plasticity/yld2000-2d.md)
- [Yld2000-3d](/plasticity/yld2000-3d.md)
- [plane stress](/plasticity/plane-stress.md)
- [earing](/quality_defects/earing.md)
- [anisotropic yield function](/plasticity/anisotropic-yield-function.md)
- [flow rule](/plasticity/levy-mises-flow-rule.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [non-associated flow rule](/plasticity/non-associated-flow-rule.md)
- [yld2004-18p yield criterion](/plasticity/yld2004-18p-yield-criterion.md)

[^R0045]: Study of Anisotropic Behavior in Sheet Metal Forming (2024), p. 1, 2, 3
[^R0047]: Stress-Invariants-Based Anisotropic Yield Functions and Its Application to Sheet Metal Plasticity (2023), p. 1, 2
[^R0048]: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis (2025), p. 4, 12, 16
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 90, 92
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 4
