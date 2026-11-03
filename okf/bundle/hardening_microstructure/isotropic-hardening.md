---
type: Model
title: isotropic hardening
description: Isotropic hardening is the strain-hardening concept in which the yield surface expands uniformly about its center, keeping its shape and without translation, as a function of plastic strain.
tags:
- hardening
- yield surface
- isotropic hardening
- plasticity
- flow stress
- constitutive model
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0096
  resource: /references/R0096.md
  title: Prediction of the yield surface evolution and some apparent non-normality effects after abrupt strain-path change using classical plasticity
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0101
  resource: /references/R0101.md
  title: Influence of yield surface curvature on flow localization in dilatant plasticity
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
- id: R0105
  resource: /references/R0105.md
  title: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor
- id: R0108
  resource: /references/R0108.md
  title: 'On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework'
- id: R0126
  resource: /references/R0126.md
  title: A plane stress anisotropic plastic flow theory for orthotropic sheet metals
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
- id: R0299
  resource: /references/R0299.md
  title: Deep learning predicts path-dependent plasticity
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
- id: R0324
  resource: /references/R0324.md
  title: Stress Update Algorithm for Non-Associated Flow Metal Plasticity
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0341
  resource: /references/R0341.md
  title: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching
- id: R0343
  resource: /references/R0343.md
  title: Necking of an Elastoplastic Metal Bar (Nonlinear Structural Materials Module Application Library)
- id: R0350
  resource: /references/R0350.md
  title: Study of the dynamic Bauschinger effect in Ti6Al4V by torsion experiments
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
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Isotropic hardening describes strain hardening in which the yield surface expands uniformly in all directions about a fixed center while keeping its shape. Its size is governed by the effective plastic strain, and the model is widely used in industry since the 1950s. It does not translate the yield surface, so it cannot capture Bauschinger or transient effects after a strain-path change. [^R0043][^R0277][^R0396]

# Key facts

### Concept and scope
- The yield surface expands uniformly without translation; it is the most widely used strain-hardening concept. [^R0043][^R0350]
- Isotropic hardening is independent of plastic flow direction, so a 3D model can be reduced consistently to plane stress by eliminating thickness components. [^R0302]
- Isotropic hardening is used for proportional loading, where the yield surface expands radially with increasing slip resistance from dislocation accumulation. [^R0324][^R0283]
- Models have been used since the 1950s and remain widely used in industry; parameters are available from suppliers and prior identification campaigns. [^R0277][^R0389]

### Limitations
- It cannot describe transient effects after strain-path change, such as early re-yielding and hardening stagnation. [^R0277]
- It is unsuitable for the Bauschinger effect because it alters elastic-plastic behaviour equally in all directions; it assumes equal tension and compression yield strength. [^R0396][^R0412]
- On DC01 steel it failed to match the measured Bauschinger stress-strain relation. [^R0396]
- Isotropic hardening alone never restored apparent normality (beta = 90 degrees) and explains only part of the experimental deviation after strain-path change. [^R0096]
- The curvature of the hardening curve has a negligible effect on the subsequent yield surface; the slope at the change point governs outward deviation. [^R0096]
- In J2 flow theory with isotropic hardening (Prandtl-Reuss type) the model tends to be overly stiff when predicting plastic instabilities such as buckling and necking. [^R0101]
- In plane-strain shear band calculations, shear localization is essentially impossible in a J2 isotropic hardening material with no voids present. [^R0101]
- Several instability criteria are derived under the restriction of isotropic hardening, limiting their applicability to materials with more complex hardening. [^R0337]
- With the Gurson version, localization needed roughly 4 to 20 times the initial void volume fraction of the kinematic version to give the same minimum localization strain. [^R0101]

### Role in combined models
- Isotropic hardening is the satisfactory base model onto which kinematic or physically-based features are added without changing monotonic predictions. [^R0277]
- In the Teodosiu-Hu model the yield surface size Y can be obtained from an isotropic model fitted to a monotonic test such as uniaxial tension. [^R0277][^R0096]
- The isotropic part can be identified independently from monotonic tests, and its parameters can be reused unchanged inside more complex combined hardening models. [^R0277]
- Kinematic hardening (translation without expansion) is often combined with isotropic hardening in cyclic loading models. [^R0043]
- In a cross-die study the Swift law with isotropic hardening and the Vegter yield function gave a conservative force prediction below experiment. [^R0302]
- In a springback comparison the isotropic model gave an unloading curve below the measured one, so it predicted too little springback; in a hat-shape case opening distances were smaller than experiment. [^R0394]
- Adding small cyclic torsion during tensile pre-deformation of CP-Cu produced nearly isotropic hardening; strain amplitude rather than frequency dominated this effect. [^R0100]

### Common hardening laws
- Perfect plasticity keeps yield stress fixed; the Ludwik law gives a power law of effective plastic strain, with n = 1 recovering linear isotropic hardening. [^R0077]
- The Voce law describes saturation with saturation value R_sat and saturation rate C_R. [^R0288][^R0077]
- The Swift and Voce laws are widely used for isotropic hardening under monotonic loading. [^R0288]
- For DC06 a modified Swift law with a second power term better fits data below about 0.1 true plastic strain. [^R0324]
- Reported final parameters for one studied steel: Cr=45, Rsat=137 MPa, K=664 MPa, n=0.32, strain offset epsilon_0=0.004. [^R0277]
- For another modelled steel: initial yield stress 450 MPa, linear hardening coefficient 129.24 MPa, saturation flow stress 715 MPa, saturation exponent 16.93. [^R0343]
- For modelled materials the tensile yield stress follows a power law with sigma0 = 1.8 GPa, epsilon0 = 0.0027 and n = 0.1. [^R0341]
- Aluminum 1100-O parameters include hardening modulus H_kappa of 11850 psi and dynamic recovery parameter Rd of 2.26. [^R0105]
- Flow surfaces should be defined by back-extrapolation or a large offset strain rather than initial yield. [^R0126]

### Assumptions
- Bauschinger effects, non-isotropic hardening at small strain, and back stresses from large-strain texture changes are neglected; hardening may depend on loading orientation and stress state. [^R0126]
- For non-porous metals, yielding is essentially unaffected by moderate hydrostatic pressure, so the yield condition depends on deviatoric invariants. [^R0104]
- The isotropic hardening variable can be described by an exponentially saturating function of the hardening variable. [^R0108]

# Equations
- Yield surface size: $Y = Y_0 + R$, where $Y$ is yield surface size, $Y_0$ initial yield stress, $R$ isotropic hardening variable. [^R0096]
- von Mises isotropic yield condition: $f = J_2 - k^2(\bar{W}) = 0$, where $J_2$ is the second deviatoric invariant, $k$ the size of the yield surface as a function of effective plastic strain. [^R0104]
- Effective plastic strain: $\bar{W}=\int_0^t \sqrt{2 D^p:D^p}\,dt$, where $D^p$ is the plastic rate-of-deformation tensor. [^R0104]
- Shear yield stress: $k = Y/\sqrt{3}$, where $Y$ is uniaxial yield stress. [^R0104]
- Ludwik law: $\sigma_{ys}=\sigma_{ys0}+k\,\varepsilon^{pe\,n}$, where $k$ is strength coefficient, $n$ hardening exponent, $\varepsilon^{pe}$ effective plastic strain. [^R0077]
- Swift-type law: $\sigma_{ys}=\sigma_{ys0}(1+\varepsilon^{pe}/\varepsilon_0)^n$, where $\sigma_{ys0}$ initial yield stress, $\varepsilon_0$ reference strain, $n$ exponent. [^R0077]
- Voce law: $R=R_{sat}(1-e^{-C_R p})$, where $R_{sat}$ saturation value, $C_R$ saturation rate, $p$ accumulated plastic strain. [^R0288]
- Swift isotropic law: $\sigma_{iso}=C_R(\varepsilon_0+\varepsilon^p)^n$, where $C_R$ strength coefficient, $\varepsilon_0$ pre-strain offset, $\varepsilon^p$ effective plastic strain, $n$ hardening exponent. [^R0324]
- Modified Swift law: $\sigma_{iso}=C_R(\varepsilon_0+\varepsilon^p)^n-C_R'(\varepsilon_0'+\varepsilon^p)^{n'}$, with second term correcting low-strain nonlinearity. [^R0324]
- Yield stress with nonlinear hardening: $\sigma_y = \sigma_{y0} + h(\bar{\varepsilon}^p)$, with $h = H\bar{\varepsilon}^p + (\sigma_{ysf}-\sigma_{y0})(1-e^{-\zeta\bar{\varepsilon}^p})$, where $H$ linear hardening coefficient, $\sigma_{ysf}$ saturation flow stress, $\zeta$ saturation exponent. [^R0343]
- Isotropic yield function: $f(\sigma,\epsilon^p)=\sigma_e(\sigma)-\sigma_Y(\epsilon^p)=0$, where $\sigma_Y$ is the current yield strength depending on effective plastic strain. [^R0389]
- Yield condition $f(\sigma)-K=0$, where $f$ defines the yield surface shape and $K$ sets its size. [^R0412]

# Practical guidance
- Identify the isotropic part from monotonic tests (e.g. uniaxial tension) and reuse those parameters when adding kinematic or physically-based features. [^R0277]
- Use back-extrapolation or a large offset strain to define flow surfaces rather than initial yield. [^R0126]
- Do not rely on isotropic hardening alone for springback, reverse loading or instability predictions where Bauschinger or transient effects matter. [^R0396][^R0394][^R0101]

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [yield surface](/plasticity/yield-surface.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [swift hardening law](/hardening_microstructure/swift-hardening-law.md)
- [statistically stored dislocation](/hardening_microstructure/statistically-stored-dislocation.md)
- [parameter identification](/testing_characterisation/parameter-identification.md)
- [monotonic loading](/testing_characterisation/monotonic-loading.md)
- [springback](/springback_residual/springback.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [combined isotropic-kinematic hardening](/hardening_microstructure/combined-isotropic-kinematic-hardening.md)
- [yield surface curvature](/plasticity/yield-surface-curvature.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 38
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 301, 302, 303
[^R0096]: Prediction of the yield surface evolution and some apparent non-normality effects after abrupt strain-path change using classical plasticity (2019), p. 6, 13
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 142, 143
[^R0101]: Influence of yield surface curvature on flow localization in dilatant plasticity (1985), p. 1, 8, 9, 10
[^R0104]: Mechanics of Materials: Plasticity (2016), p. 6
[^R0105]: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor (2022), p. 6, 10, 11
[^R0108]: On the thermodynamically consistent modeling of distortional hardening: A novel generalized framework (2014), p. 6, 14
[^R0126]: A plane stress anisotropic plastic flow theory for orthotropic sheet metals (2006), p. 3, 4
[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 1, 2, 4, 6, 7
[^R0283]: Multi-strain path deformation behavior of AA6016-T4: Experiments and crystal plasticity modeling (2022), p. 1, 10
[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 3, 8, 37, 38, 43
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 25, 88, 131
[^R0324]: Stress Update Algorithm for Non-Associated Flow Metal Plasticity (2012), p. 1, 2
[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 16
[^R0341]: The effect of tension-compression asymmetry on the formation of dynamic necking instabilities under plane strain stretching (2020), p. 7, 9
[^R0343]: Necking of an Elastoplastic Metal Bar (Nonlinear Structural Materials Module Application Library) (2023), p. 3, 4, 8
[^R0350]: Study of the dynamic Bauschinger effect in Ti6Al4V by torsion experiments (2012), p. 1
[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 15
[^R0394]: Numerical Prediction of the Spring-Back Behavior of Stamped Metal Sheets (2004), p. 3, 5, 6
[^R0396]: Refinement of a material model for springback after press forming (2018), p. 3, 6
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 285, 286, 293, 294
