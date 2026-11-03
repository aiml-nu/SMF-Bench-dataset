---
type: Model
title: yield criterion
description: A yield criterion is a mathematical condition on the stress state that defines the onset of plastic yielding under multiaxial loading, forming the yield surface in stress space.
tags:
- yield criterion
- yield surface
- plasticity
- anisotropy
- sheet metal
- stress state
sources:
- id: R0032
  resource: /references/R0032.md
  title: Yield criteria for anisotropic elasto-plastic metals
- id: R0033
  resource: /references/R0033.md
  title: 'Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review'
- id: R0034
  resource: /references/R0034.md
  title: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel
- id: R0036
  resource: /references/R0036.md
  title: Lecture 4 - Yield Criteria
- id: R0038
  resource: /references/R0038.md
  title: Slides on Yield Criteria
- id: R0041
  resource: /references/R0041.md
  title: Recent Anisotropic Yield Criteria for Sheet Metals
- id: R0042
  resource: /references/R0042.md
  title: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions
- id: R0044
  resource: /references/R0044.md
  title: 'Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter)'
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0113
  resource: /references/R0113.md
  title: Phase field modeling of the defect evolution and failure
- id: R0117
  resource: /references/R0117.md
  title: Plane strain slip line theory for anisotropic rigid/plastic materials
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0133
  resource: /references/R0133.md
  title: Fundamentals of Metal Forming
- id: R0136
  resource: /references/R0136.md
  title: The theory of plane plastic strain for anisotropic metals
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0296
  resource: /references/R0296.md
  title: Investigation of a stress based failure criterion for sheet metal
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0502
  resource: /references/R0502.md
  title: 'Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation'
- id: R0552
  resource: /references/R0552.md
  title: 'Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
- id: R0565
  resource: /references/R0565.md
  title: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A yield criterion is a mathematical condition on the stress tensor that separates elastic from elasto-plastic behaviour and defines the yield surface, typically in six-dimensional stress space. It gives the stress combinations at which plastic flow begins under multiaxial stress, usually expressed as a function of principal stresses and a reference yield stress [^R0100][^R0032][^R0033]. Points with F=0 are plastic and points with F<0 are elastic [^R0033][^R0302].

# Key facts

### Definition and form
- The yield criterion defines the stress state at which elastic deformation ends and plastic deformation begins, for any combination of stresses [^R0036].
- Deformation below yield is fully recovered on unloading; deformation beyond yield leaves a permanent plastic part [^R0036].
- The yield function is compared with a constant; plastic deformation occurs only when it reaches that constant, and the yield surface is the set of stresses where it equals the constant [^R0032].
- The yield surface must be convex under the maximum-dissipation postulate and for materials satisfying Drucker's stability postulate [^R0032][^R0051].
- The yield parameter Y may be a uniaxial yield stress at 0, 90 or 45 degrees to rolling, an average of these, or the equi-biaxial yield stress [^R0041].
- Under plane stress the yield surface reduces to a curve in the (sigma1, sigma2) plane [^R0033].
- Yield or failure strength from uniaxial tension must be related to multiaxial stress states through a yield criterion [^R0133].

### Isotropic criteria
- For isotropic materials, yield criteria are valid for linearly elastic, homogeneous, isotropic materials and depend only on principal stresses, not principal directions [^R0038].
- For isotropic materials any yield criterion can be written as a function of the three stress invariants [^R0051].
- Yielding of metals is unaffected by moderate hydrostatic pressure, so for an ideal plastic body the yield function depends only on the deviatoric stress [^R0051][^R0317].
- The yield function must be an even function of J3 for a material that unloads and reloads elastically [^R0051].
- Tresca effective stress is the largest principal stress difference; yielding occurs when it equals Y, so the maximum shear stress equals Y/2 [^R0151][^R0100].
- Von Mises uses the root-mean-square of principal stress differences; Y equals root 3 times the pure shear yield stress k [^R0151].
- On the sigma3 = 0 plane Tresca predicts yielding at lower stresses than von Mises and is the more conservative criterion [^R0151].
- Sometimes von Mises agrees better with experiments than Tresca [^R0317].
- For plane-strain wall stress limits, Tresca gives Y while von Mises gives 2Y/sqrt(3), so von Mises predicts a larger limiting drawing ratio [^R0565].
- Tresca-Guest overestimates strength under multiaxial loading and ignores the intermediate principal stress [^R0100].
- Huber-von Mises-Hencky is based on shear (distortion) strain energy and emphasises deviatoric stress [^R0100].
- Brass tends toward Tresca-like yield surfaces while aluminium follows von Mises-like behaviour in pre-stress experiments [^R0100].

### Anisotropic criteria
- Anisotropic criteria are needed because uniaxial yield stress alone does not describe multiaxial yielding of rolled sheet [^R0033].
- Hill (1948) generalised von Mises to orthotropy and is the starting point of many later anisotropic criteria [^R0041][^R0100].
- Hill 1948 needs four parameters, is computationally efficient, but cannot capture aluminium anisotropy well and predicts biaxial and plane strain yield stresses poorly [^R0353].
- Hill 1948 stress-based fitting needs uniaxial yield stresses at 0, 45 and 90 degrees plus the balanced biaxial yield stress; the r-value based fit needs rolling direction yield stress and r-values at 0, 45 and 90 degrees [^R0034][^R0302].
- Yld2000-2d needs yield stresses and r-values at 0, 45 and 90 degrees, the balanced biaxial yield stress and balanced biaxial r-value, with exponent M set to 6 or 7 for BCC steels such as DP980 [^R0034].
- Yld2000-2d gave the forming limit stress diagram closest to experiment for DP980 [^R0034].
- Advanced criteria such as Barlat 2000, BBC 2005 and Vegter are accurate only if identified with adequate experimental data, especially biaxial yield stress [^R0353].
- Criteria with more than 8 parameters (e.g. BBC 2008 with 16, Yld 2004 with 18) are needed to reproduce ear number and distribution in highly anisotropic aluminium cups [^R0353].
- Accuracy, flexibility, robustness and identification cost are in conflict; more coefficients give better accuracy but poorer robustness [^R0353].
- Hosford and Barlat criteria account for anisotropy with tension-compression symmetry but need more parameters than Hill-type models [^R0502].
- The Cazacu et al. criterion describes both asymmetry and anisotropy in yielding for hcp metals such as titanium and magnesium [^R0502][^R0131].
- The Barlat 1989 criterion describes aluminum alloys more accurately with exponent m = 8 for aluminum [^R0296].
- Higher order criteria such as Barlat's need an iterative technique to solve for stress and strain ratios [^R0296].
- Hill's 1948 criterion is closed form and convenient for analytical forming limit models [^R0296].
- The BBC2008 plane-stress criterion (Comsa and Banabic) is intended for highly orthotropic sheet; k equals 3 for BCC alloys and 4 for FCC materials [^R0385][^R0042].
- The orthotropic criterion reduces to von Mises when all ai equal 1 and bi equal 0; the full 3D form needs 17 parameters, and plane stress reduces this to 10 [^R0131].
- The quadratic invariant J2 controls anisotropic yielding but gives equal yield in tension and compression; the non-quadratic J3 allows tension-compression asymmetry [^R0131].
- Tresca and von Mises cannot describe yielding of magnesium plates because of strong anisotropy and tension-compression asymmetry [^R0131].
- The Cazacu-Barlat criterion includes the third stress invariant and is suitable for hcp metals and Mg alloys [^R0131].
- For plane strain the anisotropic criterion depends on two parameters: T (average resistance to deformation) and c (anisotropy in the flow plane), determinable from two plane-strain compression tests at 0 and 45 degrees [^R0136].
- For a material obeying maximum plastic work, the reduced plane criterion depends only on (sigma_x - sigma_y)/2 and tau_xy [^R0117].
- Hill'48 and Vegter predict tensile and shear stresses about 50 MPa from the experimental curve for H340LAD [^R0302].
- Hill's three-parameter form changes predicted forming limit strains, with m (biaxial to uniaxial yield stress ratio) dominating the biaxial side [^R0456].
- Yield criteria used in metal forming include isotropic, anisotropic, pressure-dependent and crystal-plasticity models [^R0100].

### Model comparisons and application
- CPB06ex2, Hill'48, BBC2008-8p, BBC2008-16p and von Mises were compared for side-wall wrinkling in cup drawing; CPB06ex2 gave the most accurate punch force and wrinkling profiles [^R0385][^R0389].
- Models fitted with balanced biaxial yield stress agreed well with Yld2000-2d in the biaxial region, while r-value based models using only uniaxial yield stress differed there [^R0034].
- Anisotropic criteria for AA3103-0 sheet (BBC2000, Barlat 2000-2d, Cazacu-Barlat) describe both plastic strain ratio and yield stress anisotropy [^R0041].
- Using measured strain as simulation input is not a good validation tool for comparing criteria because measurement noise exceeds the difference between criteria [^R0302].
- Tensile tests are the most used laboratory test but suffer from reliability and reproducibility problems [^R0038].
- For ductile materials the limit of stress states is governed by yielding; for brittle materials by fracture [^R0133].

### Other contexts
- In amorphous polymers the criterion must be described in local stress and strain fields rather than applied stress; the pressure-modified von Mises relation breaks down during crazing [^R0113].
- In phase field work yield onset is the maximum rate of mechanical work per unit volume, applicable to biaxial and triaxial loading [^R0113].
- Crystal-plasticity models use grain orientation and slip systems to capture microstructure-level anisotropy [^R0100].
- Model parameters may be saturating exponential functions of equivalent plastic strain, so the yield locus changes shape with hardening [^R0131].
- The yield criterion must not be violated during an increment; the stress update is corrected so the end-of-increment stress satisfies it [^R0552].
- Convexity of the yield surface and the Hessian requirements are checked over all plastic strain values [^R0131].
- Plastic response in simulation has three parts: a yield criterion, a hardening law and a flow rule [^R0353].
- With the associated flow rule, plastic strain rate is proportional to the gradient of the yield function [^R0407].
- The choice of yield criterion depends on anisotropy, loading path and computational cost [^R0353].

# Equations
- Yield condition: $\Phi(\sigma)=C$, where $\Phi$ is the yield function, $\sigma$ the stress tensor and $C$ a constant [^R0032].
- Implicit yield surface: $F(\sigma_1,\sigma_2,\sigma_3)=0$, where $\sigma_i$ are principal stresses [^R0033].
- Equivalent-stress form: $\Phi(\sigma,Y)=\sigma_{eq}-Y=0$, with $Y$ the yield parameter [^R0042].
- Tresca-Guest: $f=|\max(\sigma_1,\sigma_2,\sigma_3)-\min(\sigma_1,\sigma_2,\sigma_3)|-\sigma_Y=0$, with $\sigma_Y$ the uniaxial yield stress [^R0100].
- Tresca maximum shear at yield: $\tau_{max}=k=Y/2$ [^R0151].
- von Mises effective stress: $\bar\sigma_{VM}=\frac{1}{\sqrt{2}}[(\sigma_1-\sigma_2)^2+(\sigma_2-\sigma_3)^2+(\sigma_3-\sigma_1)^2]^{1/2}$, yielding when equal to $Y$ [^R0151][^R0572].
- Hill 1948: $f=\sqrt{F(\sigma_{yy}-\sigma_{zz})^2+G(\sigma_{zz}-\sigma_{xx})^2+H(\sigma_{xx}-\sigma_{yy})^2+2N\sigma_{xy}^2}-\bar\sigma$, where $F,G,H,N$ are anisotropy coefficients and $\bar\sigma$ the flow stress [^R0034].
- Cazacu-Barlat: $\Phi=(J_2^o/2)^{3/2}-J_3^o-\tau_Y^3=0$, with $J_2^o$, $J_3^o$ the second and third deviatoric invariants and $\tau_Y$ the shear yield stress [^R0131].
- Yield function with hardening: $\phi=\bar\sigma(\sigma)-f(\bar\varepsilon_{eq})$, with $f$ the flow stress as a function of equivalent plastic strain [^R0302].
- von Mises yield function: $f=\sqrt{\tfrac{3}{2}\sigma':\sigma'}-\sigma_Y$, with $\sigma'$ the deviatoric stress and $\sigma_Y$ the current yield stress [^R0389].
- Associated flow rule: $\dot\varepsilon^p_{ab}=\dot\lambda\,\partial U/\partial\sigma_{ab}$, with $\dot\lambda\ge 0$ [^R0407].
- Plane strain: $\tan 2\psi'=(1-c)\tan 2\psi$, relating stress and strain-rate directions with anisotropy parameter $c$ [^R0136].

# Practical guidance
- Select the criterion according to anisotropy, loading conditions and computational complexity [^R0302].
- Identify advanced criteria with adequate experimental data, especially the balanced biaxial yield stress [^R0353][^R0034].
- Use Hill 1948 when computational efficiency matters and anisotropy is moderate; use more parameter criteria for highly anisotropic aluminium cups [^R0353].
- Use Tresca when a conservative estimate is needed; von Mises gives higher limiting values [^R0151][^R0565].

# Related concepts

- [anisotropy](/plasticity/anisotropy.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [yield surface](/plasticity/yield-surface.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [hill 1948 yield criterion](/plasticity/hill-1948-yield-criterion.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [anisotropy coefficient](/plasticity/anisotropy-coefficient.md)
- [associated flow rule](/plasticity/associated-flow-rule.md)
- [hardening law](/hardening_microstructure/hardening-law.md)
- [flow rule](/plasticity/levy-mises-flow-rule.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [yield locus](/plasticity/yield-locus.md)

[^R0032]: Yield criteria for anisotropic elasto-plastic metals (1995), p. 4
[^R0033]: Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review (2016), p. 1, 2
[^R0034]: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel (2015), p. 1, 5, 7, 8, 9
[^R0036]: Lecture 4 - Yield Criteria (), p. 2
[^R0038]: Slides on Yield Criteria (2018), p. 4
[^R0041]: Recent Anisotropic Yield Criteria for Sheet Metals (2002), p. 1, 2, 6, 8
[^R0042]: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions (2000), p. 1, 2, 3
[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 31, 32
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 11, 13, 16, 31, 33, 37, 38, 48, 87, 96, 97, 104, 105, 108
[^R0113]: Phase field modeling of the defect evolution and failure (2016), p. 16, 17, 67, 68
[^R0117]: Plane strain slip line theory for anisotropic rigid/plastic materials (1973), p. 2, 3
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 63, 64, 65, 67, 68, 76, 80
[^R0133]: Fundamentals of Metal Forming (), p. 6
[^R0136]: The theory of plane plastic strain for anisotropic metals (1949), p. 2, 3
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 29, 31, 33
[^R0296]: Investigation of a stress based failure criterion for sheet metal (2008), p. 66, 67
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 23, 24, 26, 127, 128
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 82, 83, 84
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 3, 4, 5, 6, 7
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 1, 3, 6, 9, 10
[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 5, 6, 19
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 9, 10
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 151
[^R0502]: Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation (2013), p. 2
[^R0552]: Chapter 5: classification of finiteelement formulations - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 26
[^R0565]: 8 Cylindrical deep drawing - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 5, 6
[^R0572]: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 5, 6
