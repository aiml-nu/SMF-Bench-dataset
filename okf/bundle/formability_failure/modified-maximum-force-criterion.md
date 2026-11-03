---
type: Model
title: modified maximum force criterion
description: The modified maximum force criterion (MMFC) is a diffuse-necking instability model that extends Swift and Considère by letting the strain state transform toward plane strain, adding hardening that postpones fracture and allowing FLC prediction without an imperfection.
tags:
- necking
- forming limit
- MMFC
- instability
- strain path
- plane strain
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The modified maximum force criterion (MMFC) extends Swift's maximum force criterion, which marks diffuse necking onset but cannot directly evaluate forming limit curves. It is based on the observation that localized necking is always associated with plane strain. Hora and Tong proposed it in 1994 as an extension of Swift's model, with necking onset depending on the current strain ratio [^R0055][^R0055]. Hora and Tang's version extends Considère's maximum force criterion and adds hardening from the deviation of the stress state, applicable to any yield criterion and non-linear strain paths [^R0407].

# Key facts

### Mechanism
- When equilibrium cannot be kept by hardening, the strain state continuously transforms toward plane strain and the stress state changes [^R0055].
- The stress-state transformation provides additional tensile hardening that postpones fracture until the strain state is nearly plane strain and no further additional stress is available [^R0055][^R0055].
- MMFC assumes the stress state changes from the initial biaxial ratio to plane stress during localization, adding a stress increase that stabilizes diffuse necking compared with the classical maximum force criterion [^R0055].

### Assumptions and scope
- MMFC does not require an initial imperfection; it assumes strain converges during localization to a state with the minor strain rate zero, a state confirmed by FE simulations of Nakajima samples [^R0055].
- MMFC is independent of the inhomogeneity assumption and can calculate FLCs for non-linear strain paths [^R0407].
- The strain-ratio transformation depends on both hardening and yield locus, so the localized necking problem is nonlinear and the MMFC must be solved numerically for arbitrary hardening curves and yield loci; explicit approximations exist [^R0055].

### Calibration and variants
- A material-specific calibration factor e(strain ratio, thickness) controls failure initiation and was found fixed for material classes such as metastable CrNi steels, Al, Cu and other alloys [^R0055].
- The thickness-enhanced eMMFC adds a thickness-dependent term with parameters E0, p and t0 fitted from experiments [^R0407].

### Limitations
- MMFC has a singularity when the yield locus contains straight segments, as in the Barlat 2003 or BBC 2005 criteria; Banabic et al. 2015 removed it [^R0407].

# Equations
- Strain rate ratio: $\beta=\dot\varepsilon_{22}/\dot\varepsilon_{11}$, the ratio of minor to major in-plane strain rates [^R0407].
- MMFC necking criterion: $\frac{\partial\sigma_{11}}{\partial\varepsilon_{11}}+\frac{\partial\sigma_{11}}{\partial\beta}\frac{\partial\beta}{\partial\varepsilon_{11}}=\sigma_{11}$, where $\sigma_{11}$ is major stress, $\varepsilon_{11}$ is major strain and $\beta$ is the strain rate ratio [^R0407].
- Simplified condition in the source text: $\frac{d\bar{\sigma}}{d\bar{\varepsilon}} > \bar{\sigma}\left(\frac{\partial\bar{\sigma}}{\partial\varepsilon_1}\cdot\text{terms}\right)$, comparing the strain hardening term with the additional hardening from stress-state transformation; the text rendering is incomplete, so the exact form should be taken from the source paper [^R0055].
- Curvature and thickness dependent form: the classical maximum force term is augmented by a stress-state-change term scaled by $e(\beta,t)$, where $\beta$ is the strain ratio, $\kappa$ curvature and $t$ thickness [^R0055]. The source text gives this form only partially, so consult the paper for the exact expression.

# Practical guidance
- Solve the MMFC numerically for arbitrary hardening curves and yield loci, since explicit approximations exist but the general problem is nonlinear [^R0055].

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [swift criterion](/formability_failure/swift-criterion.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [yield locus](/plasticity/yield-locus.md)
- [hill's criterion](/formability_failure/hill-s-criterion.md)
- [localized necking](/formability_failure/localized-necking.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [swift hardening law](/hardening_microstructure/swift-hardening-law.md)
- [forming limit band](/formability_failure/forming-limit-band.md)
- [swift diffuse necking model](/formability_failure/swift-diffuse-necking-model.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 13, 135, 145, 146
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 225, 227
