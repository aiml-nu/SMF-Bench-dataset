---
type: Model
title: gurson model
description: The Gurson model is a porous-plasticity yield model in which void volume fraction reduces the macroscopic yield strength of a ductile metal and drives ductile damage.
tags:
- gurson model
- porous plasticity
- ductile damage
- void volume fraction
- yield criterion
- sheet metal
sources:
- id: R0039
  resource: /references/R0039.md
  title: Approximate yield criteria for anisotropic metals with prolate or oblate voids
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0058
  resource: /references/R0058.md
  title: Numerical analysis of failure in sheet metal forming with experimental validation
- id: R0101
  resource: /references/R0101.md
  title: Influence of yield surface curvature on flow localization in dilatant plasticity
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Gurson model is a micromechanical porous-plasticity yield model for a ductile metal containing voids. Void growth reduces the macroscopic yield strength, and the yield surface depends on the void volume fraction and the matrix flow stress. It reduces to von Mises (J2) plasticity for void-free material and forms the basis of many ductile damage and fracture models. [^R0050][^R0058][^R0101][^R0039]

# Key facts

### Formulation and reduction
- The model describes a porous ductile metal by extending classical plasticity to include plastic dilatancy and pressure sensitivity of flow. [^R0058]
- With no voids present the model reduces to classical Prandtl-Reuss isotropic hardening based on the Mises invariant; with no initial voids the Gurson equations reduce to Prandtl-Reuss equations. [^R0101][^R0456]
- The Gurson approach models a hollow sphere in a von Mises perfect plastic matrix. [^R0039]
- Gurson's model assumes the void-free matrix is incompressible and has identical response in tension and compression. [^R0055]
- Setting the asymmetry parameter k to zero in the Cazacu-Stewart criterion reduces it to the Gurson model. [^R0055]
- For an isotropic matrix with h=2 and sigma_H equal to sigma_eq, the Benzerga-Besson flow potential reduces to Gurson's flow potential. [^R0050]

### Assumptions and range of validity
- The model neglects void shape changes and is a good approximation for high-triaxiality behaviour of isotropic materials with equiaxed voids. [^R0050]
- Void volume fractions of practical interest for metals are typically well below one percent, and localization can set in at such low fractions. [^R0101]
- Gurson-like yield criteria are used for the elastic-plastic regime before coalescence in hybrid multi-surface models. [^R0050]

### Damage, fracture and softening
- The Gurson model alone is a softening damage model, not a fracture criterion; a separate void coalescence criterion is needed to predict failure initiation. [^R0058]
- In the early Gurson model, crack initiation and propagation follow from local softening due to void coalescence, starting at a critical void volume fraction fc over a characteristic distance lc. [^R0050]
- Void growth mainly reduces the stiffness of the void-matrix aggregate; most void growth in necking occurs in the latter stages. [^R0456]
- Strain-controlled nucleation: Gurson suggested the nucleated void fraction per unit plastic strain equals 0.3 times the volume fraction of unbroken carbide particles. [^R0456]

### Calibration and fitting
- Tvergaard used fitting constants q1=1.5, q2=1 and q3=q1^2 instead of 1 in the original model; a modified version uses q1=1.45 for anisotropic sheets. [^R0058]
- The correction factor q is not universal and should be viewed as a function of porosity; for hydrostatic loading Gurson's yield estimate is exact with q=1. [^R0050]
- Measuring void volume fraction is very challenging, so GTN parameters are usually fitted inversely to force-displacement curves; this can switch off physical phenomena and results depend strongly on mesh size. [^R0055]
- Simple two-field velocity approximations give rather poor accuracy compared with numerical simulations, so model parameters are usually calibrated against numerical results. [^R0407]

### Extensions
- For anisotropic sheets the Gurson von Mises stress is replaced by the Hill quadratic orthotropic effective stress, with Lankford coefficients entering through the anisotropy parameter r. [^R0058]
- For spherical voids in a von Mises matrix the classical criterion involves the porosity f and the macroscopic stress, with an f^2 term and a cosh term in the mean stress. [^R0407]
- For prolate/oblate spheroidal and ellipsoidal voids, the criterion uses parameters k, a_i, C and g that depend on void and unit-cell geometry; g behaves like porosity but keeps a non-zero limit when the void flattens into an elliptic crack. [^R0407]
- Gologanu and co-workers extended the model to prolate and oblate voids; other works extended it to plastic anisotropy via Hill's criterion, but these were limited to spherical and cylindrical voids. [^R0039]
- Anisotropic-matrix Gurson-type models are generally only obtained in parametric form and need numerical (spectral method) calibration of their parameters. [^R0407]

# Equations
- Gurson flow potential: $\frac{\sigma_{eq}^2}{\bar\sigma^2}+2qf\cosh\left(\frac{3}{2}\frac{\sigma_m}{\bar\sigma}\right)-1-q^2f^2=0$ where $f$ is void volume fraction, $q$ correction factor, $\sigma_{eq}$ equivalent stress, $\sigma_m$ mean stress, $\bar\sigma$ matrix flow stress. [^R0050]
- Gurson-Tvergaard-Needleman yield function: $\left(\frac{\sigma_{eq}}{\sigma_y}\right)^2+2q_1 f^* \cosh\left(\frac{3q_2\sigma_m}{2\sigma_y}\right)-(1+q_3 f^{*2})=0$ where $f^*$ is effective void volume fraction, $\sigma_y$ flow stress, $q_1,q_2,q_3$ material constants. [^R0055]
- Modified form: $\Phi = \frac{q^2}{\sigma_Y^2} + 2 q_1 f^* \cosh\left(\frac{q_2 p}{\sigma_Y}\right) - (1+q_3 f^{*2}) = 0$ where $q$ is effective stress, $\sigma_Y$ matrix flow stress, $p$ hydrostatic stress, $f^*$ damage function of porosity $f$. [^R0058]
- Gurson yield condition: $\frac{3}{2}\frac{\Sigma'_{ij}\Sigma'_{ij}}{\sigma_e^2}+2f\cosh\left(\frac{3}{2}\frac{\Sigma_m}{\sigma_e}\right)-(1+f^2)=0$ where $\Sigma$ is macroscopic stress, $\Sigma'$ its deviator, $\Sigma_m$ mean stress, $\sigma_e$ matrix flow stress. [^R0101]
- Void nucleation rate: $\dot{f}_{nucleation}=F\dot{\bar{\epsilon}}$ where $F$ is particles converted to voids per unit plastic strain and $\bar{\epsilon}$ is equivalent plastic strain. [^R0456]

# Practical guidance
- Calibrate model parameters against numerical or force-displacement results rather than direct void measurements, and check mesh-size dependence, since fitted GTN parameters can otherwise switch off physical phenomena. [^R0055][^R0407]
- Pair the Gurson model with a separate void coalescence criterion when failure initiation must be predicted. [^R0058]

# Related concepts

- [ductile fracture](/formability_failure/ductile-fracture.md)
- [void coalescence](/formability_failure/void-coalescence.md)
- [void growth](/formability_failure/void-growth.md)
- [hill quadratic yield criterion](/plasticity/hill-quadratic-yield-criterion.md)
- [prolate void](/plasticity/prolate-void.md)
- [oblate void](/plasticity/oblate-void.md)
- [void growth rate](/formability_failure/void-growth-rate.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [local approach to fracture](/formability_failure/local-approach-to-fracture.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [damage model](/formability_failure/damage-model.md)
- [hill yield criterion](/plasticity/hill-yield-criterion.md)

[^R0039]: Approximate yield criteria for anisotropic metals with prolate or oblate voids (2006), p. 3
[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 6, 50, 52, 61
[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 14, 35, 36
[^R0058]: Numerical analysis of failure in sheet metal forming with experimental validation (2001), p. 2, 3, 4, 5
[^R0101]: Influence of yield surface curvature on flow localization in dilatant plasticity (1985), p. 1, 2
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 166, 167, 185, 186
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 257, 261, 263
