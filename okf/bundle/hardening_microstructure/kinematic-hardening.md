---
type: Model
title: kinematic hardening
description: Hardening mode in which the yield surface translates in stress space around a back stress, rather than expanding, capturing the Bauschinger effect and path-dependent hardening.
tags:
- kinematic hardening
- back stress
- bauschinger effect
- yield surface
- armstrong-frederick
- springback
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0057
  resource: /references/R0057.md
  title: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0095
  resource: /references/R0095.md
  title: On the distortion of yield surface under complex loading paths in sheet metal forming
- id: R0096
  resource: /references/R0096.md
  title: Prediction of the yield surface evolution and some apparent non-normality effects after abrupt strain-path change using classical plasticity
- id: R0097
  resource: /references/R0097.md
  title: A plasticity model with yield surface distortion for non proportional loading
- id: R0098
  resource: /references/R0098.md
  title: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0101
  resource: /references/R0101.md
  title: Influence of yield surface curvature on flow localization in dilatant plasticity
- id: R0102
  resource: /references/R0102.md
  title: Capturing yield surface evolution with a multilinear anisotropic kinematic hardening model
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
- id: R0105
  resource: /references/R0105.md
  title: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor
- id: R0108
  resource: /references/R0108.md
  title: 'On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework'
- id: R0133
  resource: /references/R0133.md
  title: Fundamentals of Metal Forming
- id: R0277
  resource: /references/R0277.md
  title: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading
- id: R0283
  resource: /references/R0283.md
  title: 'Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling'
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
- id: R0291
  resource: /references/R0291.md
  title: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths
- id: R0294
  resource: /references/R0294.md
  title: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading
- id: R0299
  resource: /references/R0299.md
  title: Deep learning predicts path-dependent plasticity
- id: R0301
  resource: /references/R0301.md
  title: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
- id: R0350
  resource: /references/R0350.md
  title: Study of the dynamic Bauschinger effect in Ti6Al4V by torsion experiments
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
- id: R0394
  resource: /references/R0394.md
  title: Numerical Prediction of the Spring-Back Behavior of Stamped Metal Sheets
- id: R0396
  resource: /references/R0396.md
  title: Refinement of a material model for springback after press forming
- id: R0401
  resource: /references/R0401.md
  title: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0438
  resource: /references/R0438.md
  title: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Kinematic hardening is a strain-hardening concept in which the yield surface translates in stress space by a back stress without changing size or shape. It is needed for path-dependent hardening and the Bauschinger effect, and is mainly used for cyclic and reverse loading.[^R0364][^R0057][^R0104][^R0412]

# Key facts

### Mechanism and phenomena
- Kinematic hardening describes the Bauschinger effect by translating the yield surface, but it does not describe orthogonal strain path cross-hardening.[^R0302]
- Tensile pre-deformation of CP-Cu shifts the yield surface toward the pre-strain direction, attributed to dislocation accumulation and rearrangement.[^R0100][^R0098]
- After 1% tensile pre-strain, the tensile yield point of CP-Ti increased by about 45 MPa (about 16%).[^R0100]
- After 1% tensile pre-strain, the tensile yield point of as-received CP-Cu increased by about 35 MPa (about 24%), while the compressive direction decreased and the shear direction was unchanged.[^R0098]
- After 1% monotonic tensile pre-strain, the tensile yield point of Ti-Cu bimetal rose from 221 MPa to 288 MPa, while the compressive yield point fell from -201 MPa to -150 MPa.[^R0100]
- Back stress in Ti-Cu bimetal grew from 8.25 MPa in the as-received state to 64.84 MPa in tension after 1% tensile pre-strain, attributed to new dislocations impeding existing dislocation motion.[^R0100]
- Back stress components are minimal in the as-received state but increase significantly after plastic pre-deformation, arising from dislocation pile-up.[^R0100]
- Incoherent non-shearable precipitates acting as obstacles to dislocation motion have been proposed as a cause of pronounced kinematic hardening in some steels and aluminium alloys.[^R0100]
- Kinematic hardening dominates the first ~2% of deformation, and backstress builds up early in deformation.[^R0283]
- Kinematic hardening modulus is affected only by slip on the same slip system, unlike isotropic hardening which depends on total slip.[^R0301]
- Kinematic hardening was introduced to account for the Bauschinger effect and anisotropy of hardening.[^R0104]

### Material-specific observations
- In annealed 1100 Al after pre-straining, kinematic hardening was initially dominant but diminished with strain while isotropic hardening increased.[^R0100]
- Al 6061-T6511 showed strong kinematic hardening with yield surface contraction and negative cross-effects after pre-straining, whereas annealed 1100 Al showed expansion with positive cross-effects.[^R0100]

### Models and forms
- Kinematic hardening stress can be mapped to accumulated plastic strain linearly (Prager relation) or nonlinearly (Armstrong-Frederick or Chaboche relation).[^R0364]
- Prager linear kinematic hardening gives a constant plastic tangent modulus, with evolution constant c equal to twice that modulus.[^R0104]
- Armstrong-Frederick hardening adds memory to Prager linear kinematic hardening and captures the Bauschinger effect; setting gamma_k to zero recovers Prager's linear rule.[^R0077]
- Chaboche hardening superposes N back stress tensors, each following an Armstrong-Frederick rule.[^R0077]
- The Armstrong-Frederick law saturates the back stress; back stress saturates to (c_kin/b_kin) times the normalised yield function gradient as time goes to infinity.[^R0108]
- The nonlinear kinematic term is a quadratic term in X in the dissipation pseudo-potential, weighted by gamma, following Armstrong and Frederick.[^R0097]
- The back stress evolves in the direction of plastic strain rate (Prager) or in the direction of stress (Ziegler).[^R0302]
- In the Teodosiu-Hu model the back stress evolves through rate equations with dynamic recovery terms; its scalar effect under monotonic loading modifies the apparent isotropic hardening.[^R0277]
- In the Teodosiu-Hu model, 16 parameters were identified simultaneously from monotonic and reverse shear tests.[^R0277]
- Back-stress with memory terms allows the IK model to track deformation history under cyclic loading, which the PP model cannot do.[^R0301]
- Anisotropy from a structure tensor can evolve independently of the direction of kinematic hardening.[^R0105]
- Prior work could separate isotropic and kinematic parts rigorously only for the Armstrong-Frederick kinematic model.[^R0294]
- Armstrong-Frederick type kinematic hardening was a major modelling approach before newer multiple-yield-surface and distortional hardening models.[^R0299]
- Multilayer (nested surface) models reduce exactly to classical J2 plasticity for linear kinematic hardening regardless of the number of surfaces.[^R0102]

### Cyclic loading and parameters
- Classical models assume kinematic hardening parameters are fixed over all cycles, identified from the first quarter cycle or a stabilized cycle; in reality they change over time.[^R0364]
- Kinematic hardening parameters of the tested materials are generally time/cycle dependent, so a single set of values is not valid for all fatigue cycles.[^R0364]
- Cyclic kinematic hardening is characterised by a linear parameter C1 and a nonlinear parameter gamma1, each estimated versus fatigue cycle.[^R0364]
- Parameters are estimated using a 0.05% offset yield stress rather than 0.2%, because 0.2% offset may fall outside the cyclic stress-strain curve.[^R0364]
- For 508 LAS, fits were limited to 2% strain for the elastic limit case and 5% for the offset cases, consistent with the ASME Section III limit of 5% maximum accumulated local strain.[^R0364]
- At 22 C the 508 LAS base metal linear C1 was about 2358 MPa and nonlinear C1 about 1066 MPa (elastic limit of 424 MPa); at 300 C values were much larger (linear C1 about 9319 MPa, nonlinear C1 about 20090 MPa).[^R0364]
- Under cyclic loading of 508 LAS at room temperature, the nonlinear C1 rose from about 1.7e5 MPa at cycle 1 to about 1e5 MPa at mid-life.[^R0364]
- For 316 SS weld cyclic tests, linear C1 at elastic limit was mostly sensitive to temperature and test method, while nonlinear gamma1 was sensitive to both temperature and test method.[^R0364]
- For Aluminum 1100-O the kinematic hardening modulus is 1.24E6 psi and the recovery parameter is 0.0245.[^R0105]

### Limitations
- A simple kinematic hardening model cannot describe work hardening stagnation and transient hardening seen in reversed loading.[^R0302]
- Kinematic hardening can simulate the Bauschinger effect but is inadequate because its stress depends linearly on strain beyond the plastic limit (linear form).[^R0396]
- Adding kinematic hardening terms changes monotonic predictions unless compensated, a drawback for industrial back-compatibility.[^R0277][^R0294]
- The thickness direction cannot simply be eliminated in plane stress formulations; back stress in the thickness direction must be compensated.[^R0302]
- The von Mises with kinematic hardening model was unsuccessful in predicting side-wall wrinkling when both measured cross sections were considered.[^R0385]
- Under nonproportional stressing, the kinematic hardening version is significantly less stiff than the isotropic (Gurson) model because the kinematic yield surface has relatively higher curvature.[^R0101]
- For the kinematic hardening solid, the ratio of void fraction at localization to initial void fraction is between 2 and 4, versus 4 to 20 for isotropic hardening.[^R0101]
- Purely kinematic models give nearly the same springback as other models for smooth strip drawing geometry, but define an extreme springback bound for sharp geometry.[^R0288]
- Adding kinematic hardening was found not to significantly change predicted results for AA5754.[^R0291]

### Springback and forming
- Kinematic hardening involves translation of the yield surface, whereas isotropic hardening involves symmetrical expansion; both are needed for forming simulations with strain path changes.[^R0350]
- Kinematic hardening behaviour plays an essential role in FEM springback prediction.[^R0350]
- Kinematic hardening is often required to better predict springback or failure in later stages of process development.[^R0277]
- Isotropic hardening cannot predict cyclic effects from draw-bead and bending/unbending, so a kinematic law is needed for residual stress and springback prediction.[^R0438]
- In drawbead experiments an isotropic hardening assumption did not adequately model strain hardening, whereas a kinematic assumption accounting for cyclic hardening was necessary.[^R0456]
- Springback simulation with the Yoshida-Uemori kinematic hardening model agrees well with experiments, whereas isotropic hardening predictions differ clearly.[^R0401]
- GND development is associated with kinematic hardening and dominates early hardening, while SSDs multiply faster during later isotropic hardening.[^R0283]
- Only about 0.31% of normalized shear strain occurred on slip systems that reversed during the strain path change, so kinematic hardening was judged not relevant and its coefficient was set to 1.[^R0291]

### Apparent yield surface and non-normality
- Kinematic hardening has the most important effect on the apparent yield surface and non-normality among the factors studied (rate sensitivity, isotropic hardening, kinematic hardening, elasticity).[^R0096]
- With kinematic hardening, the angle beta decreases rapidly and converges to about 60 degrees rather than 90 degrees, depending on saturation parameters.[^R0096]
- The yield surface can translate so far that it no longer contains the stress-space origin and no longer coincides with iso-work contours.[^R0096]
- Anisotropic kinematic hardening developed during preloading can account for a relevant part of the apparent yield surface evolution observed in experiments.[^R0102]
- In the kinematic model the Cauchy stress is replaced by a relative stress equal to stress minus back stress.[^R0057]
- Purely isotropic hardening models are insufficient for path-dependent hardening and the Bauschinger effect.[^R0057]
- For the kinematic model the relevant plane-strain localization strain was slightly larger than isotropic with a higher initial void fraction (n = 5, initial band void fraction 0.001 versus 0.01).[^R0101]
- A linear combined hardening model fitted to unloading curves must be approximated separately for each pre-strain, because the unloading shape changes with pre-strain.[^R0394]
- Under the linear kinematic model, the back stress is proportional to plastic strain, so the yield surface translates in the direction of the plastic strain increment.[^R0412]

# Equations
- Relative stress: $\tau = \sigma - \beta$, where $\tau$ is relative stress, $\sigma$ Cauchy stress, $\beta$ back stress.[^R0057]
- Translated yield surface: $f(\sigma-\alpha,k)=0$, where $\alpha$ is back stress and $k$ the size of the yield surface.[^R0104]
- Linear (Prager) kinematic rule: $d\alpha = \tfrac{2}{3} C_1 \, d\varepsilon^{pl}$, where $C_1$ is the hardening modulus and $d\varepsilon^{pl}$ the plastic strain increment.[^R0364]
- Nonlinear (Armstrong-Frederick/Chaboche) rule: $d\alpha = \tfrac{2}{3} C_1 \, d\varepsilon^{pl} - \gamma_1 \alpha \, dp$, where $\gamma_1$ is the dynamic recovery constant and $p$ the accumulated plastic strain.[^R0364]
- Armstrong-Frederick back stress evolution: $\dot{\sigma}_{back}=\frac{2}{3}C_k\dot{\varepsilon}^p-\gamma_k\dot{\varepsilon}^{pe}\sigma_{back}$, where $C_k$ is the kinematic hardening modulus and $\gamma_k$ the kinematic parameter.[^R0077]
- Armstrong-Frederick saturation form: $\dot{X}=C_X\left(X_{sat}\,\mathbf{n}-X\right)\dot{\lambda}$, where $C_X$ is the saturation rate, $X_{sat}$ the saturation value, $\mathbf{n}$ the saturation direction and $\lambda$ the plastic multiplier.[^R0288]
- Yield function with back stress: $F=f(\sigma-\alpha)-K=0$, where $\alpha$ is back stress and $K$ the yield surface size.[^R0389]
- Von Mises yield with kinematic hardening: $\sqrt{\frac{3}{2}}\,\|S_{ij}-\alpha^{d}_{ij}\|-Y=0$, where $S_{ij}$ is deviatoric stress, $\alpha^d_{ij}$ the deviatoric back stress and $Y$ the yield strength.[^R0412]
- Linear kinematic law: $\alpha_{ij}=C\,\epsilon^{p}_{ij}$, where $C$ is a material constant and $\epsilon^p_{ij}$ the plastic strain.[^R0412]

# Practical guidance
- Kinematic hardening parameters should be estimated with a 0.05% offset yield stress for cyclic data, since 0.2% may exclude the substantial inelastic region.[^R0364]
- Fit kinematic parameters over strain ranges matching the application; for ASME-type design limits, fit up to 5% strain.[^R0364]
- Match the chosen yield definition (elastic limit, 0.05%, 0.1%, 0.2% offset) to the model parameters.[^R0364]
- Compensate added kinematic terms so monotonic predictions remain consistent with the reference isotropic parameters.[^R0277][^R0277]
- Use combined isotropic-kinematic (modified Chaboche-type) laws to capture the Bauschinger effect for springback prediction.[^R0438]

# Related concepts

- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [back stress](/hardening_microstructure/back-stress.md)
- [yield surface](/plasticity/yield-surface.md)
- [springback](/springback_residual/springback.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [chaboche model](/hardening_microstructure/chaboche-model.md)
- [strain path change](/hardening_microstructure/strain-path-change.md)
- [geometrically necessary dislocation](/hardening_microstructure/geometrically-necessary-dislocation.md)
- [reverse shear test](/testing_characterisation/reverse-shear-test.md)
- [combined hardening](/hardening_microstructure/combined-hardening.md)
- [combined isotropic-kinematic hardening model](/hardening_microstructure/combined-isotropic-kinematic-hardening-model.md)

[^R0057]: Analysis of formability of advanced high strength steel sheets with phenomenologically based failure criteria with separate treatment of instability, shear and normal fracture (2011), p. 6
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 305, 306
[^R0096]: Prediction of the yield surface evolution and some apparent non-normality effects after abrupt strain-path change using classical plasticity (2019), p. 1, 6, 14, 15, 17, 20
[^R0097]: A plasticity model with yield surface distortion for non proportional loading (2001), p. 4
[^R0098]: Experimental identification of CP-Cu yield surface and its evolution due to complex loading pre-deformation (2025), p. 8
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 11, 12, 54, 55, 118, 119, 121, 137, 138, 141, 160, 163
[^R0101]: Influence of yield surface curvature on flow localization in dilatant plasticity (1985), p. 1, 8, 9
[^R0102]: Capturing yield surface evolution with a multilinear anisotropic kinematic hardening model (2016), p. 1, 2, 3, 7
[^R0104]: Mechanics of Materials: Plasticity (2016), p. 7
[^R0105]: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor (2022), p. 4, 6, 11
[^R0108]: On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework (2014), p. 7
[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 1, 2, 4, 6
[^R0283]: Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling (2022), p. 6, 9
[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 3, 8, 18, 20, 35, 37, 43
[^R0291]: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths (2012), p. 8, 10
[^R0294]: Strain-path dependent hardening models with rigorously identical predictions under monotonic loading (2021), p. 2, 6
[^R0299]: Deep learning predicts path-dependent plasticity (2019), p. 1
[^R0301]: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks (2025), p. 5, 8
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 25, 29, 33, 86, 87, 88, 142, 143
[^R0350]: Study of the dynamic Bauschinger effect in Ti6Al4V by torsion experiments (2012), p. 1
[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 22, 23, 24, 25, 44, 45, 59, 61, 62, 70, 71, 81, 88, 215, 216, 217, 218, 219, 291, 299, 302, 305, 307, 309
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 7, 8
[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 16
[^R0394]: Numerical Prediction of the Spring-Back Behavior of Stamped Metal Sheets (2004), p. 3, 4
[^R0396]: Refinement of a material model for springback after press forming (2018), p. 3, 6
[^R0401]: Work-hardening Behavior and Springback Simulation of Lean Duplex Stainless Steel (NSSC 2120) (2021), p. 1, 3
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 294, 295, 296
[^R0438]: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components (2018), p. 19
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 179, 184
