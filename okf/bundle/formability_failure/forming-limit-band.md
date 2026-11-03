---
type: Model
title: forming limit band
description: A band bounded by upper and lower forming limit curves that covers the full scatter of forming limit curves for a material, reflecting variation in material parameters and test conditions.
tags:
- forming limit
- fld
- scatter
- material variability
- delta method
- sheet metal
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0059
  resource: /references/R0059.md
  title: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The forming limit band is a region between upper and lower forming limit curves that covers the whole dispersion of forming limit curves for a material. It was proposed by Janssens et al. to account for batch variation and test conditions. It is considered a more general concept than a single forming limit curve [^R0059][^R0407].

# Key facts
- Janssens et al. proposed the band as a region covering the whole dispersion of forming limit curves [^R0059].
- The band is proposed as a more general concept than a single forming limit curve, covering the entire dispersion [^R0407].
- Accepting the FLC as a band gives more accurate results in application than a single curve [^R0059].
- Band width is attributed to scatter in material parameters and to batch variation and test conditions [^R0055][^R0407].

### Parameter contributions (DC04 steel, 0.85 mm, Delta method)
- Variability of the Swift hardening coefficients drives the largest band width in the plane-strain region, where the hardening exponent n is most influential [^R0055].
- Variability of the anisotropy coefficients r0 and r90 mainly affects the equibiaxial and tension-compression regions and the left branch of the forming limit curve [^R0055].
- The right branch of the forming limit curve is most sensitive to variability overall [^R0055].

# Equations
- Delta method variance of a function f of random material parameters: $\mathrm{Var}(f) \approx D^{T}\,\Sigma\,D$ [^R0055], where $D$ is the matrix of first-order partial derivatives of f with respect to the parameters and $\Sigma$ is their variance-covariance matrix.

# Practical guidance
- Treat the forming limit curve as a band rather than a single curve for more accurate application results [^R0059].

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [delta method](/process_design_simulation/delta-method.md)
- [swift hardening law](/hardening_microstructure/swift-hardening-law.md)
- [hill48 yield criterion](/plasticity/hill48-yield-criterion.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 137, 138
[^R0059]: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models (2024), p. 17, 21
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 222, 223
