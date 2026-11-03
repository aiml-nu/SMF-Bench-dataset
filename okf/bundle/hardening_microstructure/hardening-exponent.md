---
type: Property
title: hardening exponent
description: The hardening exponent (n, or m in some formulations) is the power-law exponent that sets how strongly a sheet metal's flow stress rises with plastic strain, and it strongly controls forming limits.
tags:
- hardening exponent
- power-law hardening
- flow curve
- forming limit
- strain hardening
- biaxial
sources:
- id: R0106
  resource: /references/R0106.md
  title: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal
- id: R0286
  resource: /references/R0286.md
  title: 'Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework'
- id: R0320
  resource: /references/R0320.md
  title: Forming Limit Diagram (FLD) for sheet metal forming applications
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0391
  resource: /references/R0391.md
  title: A Closed Form Solution for Predicting Springback in Bending of Beams Including Hardening Effect
- id: R0392
  resource: /references/R0392.md
  title: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The hardening exponent is the exponent in a power-law flow curve that describes how strongly stress rises with plastic strain. It is usually written as n in the Hollomon form and as m in some stress-strain representations where it can depend on loading direction. It differs between uniaxial and balanced biaxial tension and governs the shape and biaxial dependence of forming limits.

# Key facts

### Definition and admissible range
- The power-law representation tau = kappa gamma^m requires 0 < m < 1, and the scale factor kappa may depend on the path direction theta [^R0286]
- The initial hardening rate is m times kappa divided by eta in the alternative law, suggesting eta is usually less than m in practice [^R0286]
- The exponent n indicates how marked the work hardening is; higher n means stronger hardening [^R0392]
- Hardening exponent is obtained as the slope of log stress versus log strain over the strain range from the end of yield transition up to the ultimate tensile strength [^R0391]

### Values reported
- Typical aluminium alloy hardening exponents were qualitatively modelled with m(0) near 0.55 and m(pi/4) near 0.25-0.45, with variation around 0.3 [^R0286]
- Fitted hardening exponents were 0.1282 for CR-4 1 mm, 0.0764 for EN-3B 3 mm and 0.1530 for EN-3B 5 mm [^R0391]
- For AISI 304 stainless steel sheet in air bending, fitted n values lay between about 0.419 and 0.435 [^R0392]
- In AA5182 the hardening exponent in balanced biaxial tension (about 0.256 to 0.272 default and corrected) is lower than uniaxial (about 0.289 to 0.302) [^R0106]

### Effect on forming limits
- For Al alloys the average FLC0 is about equal to n, and for Fe alloys it is about 1.5 n, based on literature data for about 1 mm sheets [^R0320]
- The strain-based FLD is strongly governed by n and R, while p affects only the right branch [^R0320]
- For Hollomon hardening, the maximum force criteria predict a plane strain limit major strain equal to n [^R0337]
- Increasing the hardening coefficient changes the FLD significantly, as the FLD is sensitive to strength and hardening parameters [^R0337]
- Increasing the hardening exponent increases the strain-rate induced delay of necking, and the limit strain for a time-independent material tends toward the value of N [^R0455]
- Plane strain to axisymmetric ductility ratio increases as the hardening exponent decreases [^R0455]

# Equations
- Power-law stress-strain relation at fixed direction theta: $\tau(\gamma,\theta)=\kappa(\theta)\gamma^{m(\theta)}$, where $\tau$ is radial stress, $\gamma$ the work-conjugate strain, $\kappa$ the scale factor and $m$ the hardening exponent [^R0286]
- Power-law hardening: $\sigma_{eq}=K\,\varepsilon_{eq}^{\,n}$, where $\sigma_{eq}$ is equivalent true stress, $\varepsilon_{eq}$ equivalent true strain, $K$ the strength coefficient and $n$ the hardening exponent [^R0320]

# Practical guidance
- Use a higher hardening exponent when stronger strain hardening is expected, since it raises the limit strain and delays necking [^R0455][^R0392]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [power law hardening](/hardening_microstructure/power-law-hardening.md)
- [balanced biaxial tension](/plasticity/balanced-biaxial-tension.md)
- [differential hardening](/hardening_microstructure/differential-hardening.md)
- [yield locus](/plasticity/yield-locus.md)
- [strain rate sensitivity factor](/rate_temperature/strain-rate-sensitivity-factor.md)
- [Hill zero extension model](/formability_failure/hill-zero-extension-model.md)
- [swift hardening law](/hardening_microstructure/swift-hardening-law.md)
- [maximum force criterion](/formability_failure/maximum-force-criterion.md)
- [ludwik equation](/hardening_microstructure/ludwik-equation.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [potential hardening model](/hardening_microstructure/potential-hardening-model.md)

[^R0106]: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal (2007), p. 4
[^R0286]: Differential Hardening in Sheet Metal Under Biaxial Loading: A Theoretical Framework (1992), p. 3, 4, 7
[^R0320]: Forming Limit Diagram (FLD) for sheet metal forming applications (2021), p. 3, 5
[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 9, 10
[^R0391]: A Closed Form Solution for Predicting Springback in Bending of Beams Including Hardening Effect (2009), p. 4
[^R0392]: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet (2023), p. 4, 7
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 259, 274, 277
