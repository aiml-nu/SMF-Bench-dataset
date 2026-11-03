---
type: Model
title: hardening law
description: Constitutive relation between flow stress and plastic strain that describes work hardening in sheet metal forming and springback models.
tags:
- hardening
- flow stress
- swift law
- voce law
- constitutive model
- springback
sources:
- id: R0034
  resource: /references/R0034.md
  title: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel
- id: R0068
  resource: /references/R0068.md
  title: Springback
- id: R0131
  resource: /references/R0131.md
  title: Micromechanical Modeling of the Deformation of HCP Metals
- id: R0296
  resource: /references/R0296.md
  title: Investigation of a stress based failure criterion for sheet metal
- id: R0298
  resource: /references/R0298.md
  title: Comparison of nonlinear strain path correction models for the FLD characterization
- id: R0303
  resource: /references/R0303.md
  title: Path independent forming limits in strain and stress spaces
- id: R0342
  resource: /references/R0342.md
  title: 'Damage in sheet metal forming: prediction of necking phenomenon'
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0497
  resource: /references/R0497.md
  title: 'Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015'
- id: R0509
  resource: /references/R0509.md
  title: Uncertainty quantification for conical hole expansion test of DP800 sheet metal
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A hardening law is a constitutive relation giving flow stress as a function of plastic strain (or accumulated shear), describing how strength increases during plastic deformation. Common forms include linear, Voce, Swift (power-law), Hollomon, exponential saturation and phenomenological fits. The choice of law strongly affects predicted forming limits, springback and force/geometry in incremental forming.

# Key facts

### Common forms and parameters
- Linear hardening has a constant hardening modulus h0; Voce hardening saturates to a saturation stress tau_inf [^R0131]
- Twinning hardening keeps h0 up to a reference shear and then increases with a power law, modelling a sudden stress rise when twinning saturates [^R0131]
- In a calibrated magnesium model, basal slip used linear hardening with h0 = 10 MPa, prismatic and pyramidal slip used Voce hardening with h0 = 7500 MPa, and twinning used h0 = 200 MPa with gamma_ref = 0.11 and m = 10 [^R0131]
- Typical hardening laws are a power (Swift-type) form with offset strain and an exponential saturation form, used to compute the yield stress at the necking limit [^R0303]
- The Hollomon hardening law with strain-rate dependence was used in a perturbation analysis, though other laws can be substituted [^R0342]
- A Swift-Voce combined hardening law was fitted from tensile tests to plot stress based diagrams [^R0298]
- A phenomenological law with constants c1 = 528.27 MPa, c2 = 33.96, c3 = 10.35, c4 = 0.71 fitted DP800 data, combining tensile strain up to about 0.12 with bulge strain up to about 0.4 [^R0509]
- This phenomenological law fitted DP800 better than several power hardening laws [^R0509]

### Material-specific findings
- For DP980 the Swift law was used with constants fitted by regression to tensile data [^R0034]
- For DP980, the n-value from biaxial data (0.044) gave forming limit stresses closer to experiment than the uniaxial n-value (0.059) over the uniaxial to plane strain range; higher n lowered calculated limit stresses in all states [^R0034]
- The power hardening law used in one analysis is not always the best model for aluminum alloys [^R0296]
- A Ghosh hardening model has previously been incorporated into forming limit analysis with reasonable results [^R0296]
- A Voce hardening model may give better agreement with experimental data for aluminum, but its use requires better understanding of the model [^R0296]
- For AA 3003 the flow stress was approximated by a Swift law, with Hill'48 used for plastic anisotropy [^R0497]
- The FE simulations use a Swift hardening law for the isotropic steel and aluminium cases [^R0342]

### Effects on springback and incremental forming
- Springback predictions differ mainly by the assumed constitutive law: perfectly plastic, linear hardening, or power-law hardening [^R0068]
- Yoshida-Uemori and homogeneous yield-function-based anisotropic hardening models can predict the Bauschinger effect, transient hardening and permanent softening [^R0353]
- For materials with a clear Bauschinger effect but little texture anisotropy, a suitable yield criterion plus elastic modulus degradation combined with the Yoshida-Uemori model improves springback accuracy [^R0353]
- For materials with small Bauschinger effect but strong texture anisotropy, an anisotropic yield criterion is more important for springback accuracy [^R0353]
- In SPIF simulation of an axisymmetric part, mixed isotropic/kinematic hardening was more accurate than simple isotropic hardening, and kinematic hardening better predicted part geometry [^R0497]
- The influence of kinematic hardening on force prediction was less significant than other choices in one comparison [^R0497]
- Saturation in the hardening law converts strain discrepancies into smaller apparent stress discrepancies, without changing information about path independence [^R0298]

# Equations
- Swift law: $\bar{\sigma}=K(\varepsilon_0+\bar{\varepsilon}_p)^n$, where $\bar{\sigma}$ is flow stress, $K$ strength coefficient, $\varepsilon_0$ prestrain offset, $\bar{\varepsilon}_p$ effective plastic strain, $n$ strain hardening exponent [^R0034][^R0303]
- Strain hardening index: $n=\frac{\sigma_f}{\sigma_f-\sigma_y}\,\varepsilon_f^{p}$, where $\sigma_f$ flow stress at uniform elongation, $\sigma_y$ yield stress, $\varepsilon_f^{p}$ plastic true strain at uniform elongation [^R0068]
- Voce hardening modulus: $h(\bar{\gamma}) = h_0\left(1-\frac{\tau_0}{\tau_\infty}\right)\exp\left(-\frac{h_0\bar{\gamma}}{\tau_\infty}\right)$, where $h_0$ initial hardening modulus, $\tau_0$ initial strength, $\tau_\infty$ saturation stress, $\bar{\gamma}$ accumulated shear [^R0131]
- Exponential saturation: $\bar{\sigma}=A-B\exp(-C\bar{\varepsilon}_p)$, with constants $A$, $B$, $C$ [^R0303]
- Phenomenological DP800 law: $\sigma_y(\bar{\varepsilon}) = c_1\left(1+\frac{c_2\bar{\varepsilon}}{(1+c_3\bar{\varepsilon}^{c_4})^{1/c_4}}\right)$, where $c_1$ to $c_4$ are fitted constants and $\bar{\varepsilon}$ equivalent plastic strain [^R0509]

# Practical guidance
- Parameters of a power-law hardening law can be fitted from yield stress, ultimate tensile strength and uniform elongation [^R0068]
- For aluminum alloys, consider Ghosh or Voce laws in place of the power law, since the power law is not always the best fit [^R0296]
- For SPIF-type incremental forming, mixed isotropic/kinematic hardening is recommended for better force and geometry prediction [^R0497]
- For springback, select the anisotropic yield criterion or Bauschinger-capable model according to whether the Bauschinger effect or texture anisotropy dominates [^R0353]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [springback](/springback_residual/springback.md)
- [prestrain](/hardening_microstructure/prestrain.md)
- [forming limit stress diagram](/formability_failure/forming-limit-stress-diagram.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [crystal plasticity model](/plasticity/crystal-plasticity-model.md)
- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [stress based forming limit diagram](/formability_failure/stress-based-forming-limit-diagram.md)
- [equivalent strain](/plasticity/equivalent-strain.md)
- [effective plastic strain](/hardening_microstructure/effective-plastic-strain.md)

[^R0034]: Influences of Yield Criteria on Stress Based Forming Limit Diagram of DP980 Steel (2015), p. 6, 10
[^R0068]: Springback (2006), p. 2, 5
[^R0131]: Micromechanical Modeling of the Deformation of HCP Metals (2008), p. 25, 32
[^R0296]: Investigation of a stress based failure criterion for sheet metal (2008), p. 67
[^R0298]: Comparison of nonlinear strain path correction models for the FLD characterization (2025), p. 4, 5
[^R0303]: Path independent forming limits in strain and stress spaces (2012), p. 5, 7
[^R0342]: Damage in sheet metal forming: prediction of necking phenomenon (2001), p. 2, 11, 12
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 7, 8
[^R0497]: Single point incremental forming: An assessment of the progress and technology trends from 2005 to 2015 (2017), p. 19, 20
[^R0509]: Uncertainty quantification for conical hole expansion test of DP800 sheet metal (2024), p. 2, 3
