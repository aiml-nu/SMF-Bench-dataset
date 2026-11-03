---
type: Equation
title: considere criterion
description: 'Considère criterion: necking onset in uniaxial tension occurs at the maximum of nominal (engineering) stress, equivalently where true stress equals the work-hardening (tangent) rate.'
tags:
- necking
- instability
- considere
- uniaxial tension
- sheet metal forming
- diffuse necking
aliases:
- consid\u00e8re criterion
sources:
- id: R0054
  resource: /references/R0054.md
  title: Failure analysis based on microvoid growth for sheet metal during uniaxial and biaxial tensile tests
- id: R0334
  resource: /references/R0334.md
  title: Necking and Fracture during Tensile Testing
- id: R0336
  resource: /references/R0336.md
  title: Analysis of necking based on a one-dimensional model
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0413
  resource: /references/R0413.md
  title: Microstructural control of aluminum sheet used in automotive applications
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Considère criterion states that necking onset in uniaxial tension corresponds to the maximum pulling force, i.e. the peak of the nominal stress versus nominal strain curve [^R0054][^R0334]. In true-stress terms, the condition is that the rate of true stress increase equals the true stress, $d\sigma_1/d\varepsilon_1=\sigma_1$ [^R0337][^R0054]. The criterion is a diffuse-necking condition and is known to predict onset earlier than localized-necking criteria [^R0337].

# Key facts

### Onset condition
- Necking onset occurs at the maximum nominal stress, where the second derivative of energy density with respect to stretch is zero [^R0336].
- Equivalently, the true stress at necking onset equals the incremental (tangent) modulus of true stress versus logarithmic strain [^R0336].
- Considère proposed in 1885 that necking onset in a tensile round bar is the attainment of maximum pulling force [^R0054].
- A neck can grow when the work-hardening rate $d\sigma/d\varepsilon$ equals the true stress, a purely geometric instability criterion [^R0413].

### Predicted strains
- For the linear work-hardening material in the report (sY 300 MPa, K 1000 MPa), necking is predicted at a nominal strain of about 100%; for the Voce-law material it is about 10% [^R0334].
- With power-law flow curve, uniform strain equals the work-hardening exponent n, but n greatly overestimates measured elongation in AA5182 [^R0413].
- For AA5182 the intersection of flow stress and work-hardening rate curves predicts uniform strain of 22%, in agreement with experiment [^R0413].
- For Hollomon-type hardening the criterion gives sub-tangent Z equal to one [^R0337].

### Scope and limitations
- The criterion is broadly reliable but gives no information about what happens after neck development or when fracture occurs [^R0334].
- Bifurcation-based necking onset is delayed beyond the Considère criterion for finite-thickness blocks [^R0336].
- Considère's criterion predicts diffuse necking significantly earlier than localized necking criteria such as Hill 1952 and Hora [^R0337].
- Swift extended diffuse necking theory to biaxially stretched sheets, and Hill developed the first local necking theory assuming a narrow band with zero strain along its length [^R0054].
- For metals, the ratio of the incremental tangent modulus at maximum load to Young's modulus equals $\sigma_m/E$, typically less than $10^{-2}$ [^R0336].
- For slender blocks with $\sigma L/(Eh)$ of order 1, the block becomes unstable under prescribed elongation practically immediately upon attaining the Considère strain [^R0336].

# Equations
- Necking onset in simple tension: $\frac{d\sigma_{11}}{d\varepsilon_{11}}=\sigma_{11}$, where $\sigma_{11}$ is major true stress and $\varepsilon_{11}$ major true strain [^R0054][^R0337].
- Consideré condition at onset: $\frac{d^2 w}{d\lambda^2}(\lambda_m)=0$, where $w$ is energy density per unit volume, $\lambda$ stretch and $\lambda_m$ the stretch at maximum nominal stress [^R0336].
- True-stress form: $\sigma^m = E_t^m$, where $\sigma$ is true stress, $E_t$ the tangent modulus of true stress versus logarithmic strain, evaluated at onset state $m$ [^R0336].
- Tangent modulus at maximum load: $E_t^m/E=\sigma_m/E$, where $\sigma_m$ is stress at maximum load and $E$ is Young's modulus [^R0336].
- Tensile force: $F_1=\sigma_1 l_2 l_3$, where $l_2$ and $l_3$ are current cross-section dimensions [^R0337].
- Uniform strain with power-law hardening: $n=\varepsilon_u$, where $n$ is the work-hardening exponent and $\varepsilon_u$ the uniform strain [^R0413].

# Practical guidance
- Use the intersection of the flow stress and work-hardening rate curves to estimate uniform strain; this matched experiment for AA5182 [^R0413].
- Do not use the power-law exponent n as the uniform strain without checking; it greatly overestimated elongation for AA5182 [^R0413].

# Related concepts

- [necking](/formability_failure/necking.md)
- [nominal stress](/plasticity/nominal-stress.md)
- [ultimate tensile stress](/formability_failure/ultimate-tensile-stress.md)
- [bifurcation](/formability_failure/bifurcation.md)
- [elastic unloading](/springback_residual/elastic-unloading.md)
- [swift criterion](/formability_failure/swift-criterion.md)
- [maximum force criterion](/formability_failure/maximum-force-criterion.md)
- [diffuse necking](/formability_failure/diffuse-necking.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0054]: Failure analysis based on microvoid growth for sheet metal during uniaxial and biaxial tensile tests (2013), p. 9
[^R0334]: Necking and Fracture during Tensile Testing (2020), p. 4
[^R0336]: Analysis of necking based on a one-dimensional model (2016), p. 14, 19, 23
[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 7, 10
[^R0413]: Microstructural control of aluminum sheet used in automotive applications (1995), p. 7, 8
