---
type: Property
title: strength coefficient
description: K is the strength coefficient of the power-law (Hollomon) flow curve, giving the flow stress scale, equal to true stress at unit true strain.
tags:
- flow curve
- hollomon
- strength coefficient
- strain hardening
- material property
- sheet metal
sources:
- id: R0059
  resource: /references/R0059.md
  title: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0212
  resource: /references/R0212.md
  title: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100)
- id: R0318
  resource: /references/R0318.md
  title: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test
- id: R0369
  resource: /references/R0369.md
  title: Determination of Strain-hardening Exponent, n-value (Practical 5)
- id: R0392
  resource: /references/R0392.md
  title: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The strength coefficient K is the scale constant in the power-law (Hollomon) flow curve sigma = K epsilon^n, giving the true stress at a true strain of 1 [^R0369][^R0576]. It is determined together with the strain hardening exponent n by fitting tensile data [^R0212]. Because sheet forming reaches strains beyond the tensile range, the fitted law is extrapolated to describe flow stress there [^R0412].

# Key facts

### Definition and determination
- K is the intercept of the ln sigma versus ln epsilon straight-line fit, i.e. the intercept of the log-log flow curve at unit strain, with K = 10^(log K) [^R0412][^R0369].
- K can be evaluated from a single point as sigma divided by epsilon raised to n [^R0412][^R0576].
- K should be taken from full stress-strain data; two-point evaluation is only a rough approach when data are scarce [^R0412].

### Typical values
- 1100-O aluminum about 180 MPa; annealed copper about 315 MPa; annealed 304 stainless about 1275 MPa; cold rolled 4135 steel about 1100 MPa [^R0151].
- Heat treated 2024-T4 aluminum about 690 MPa, while 6061-T6 about 410 MPa with n of only 0.05, showing K and n vary independently with temper [^R0151].
- Copper annealed K = 530 MPa (n = 0.44) and 2024-T3 aluminum K = 450 MPa (n = 0.16) [^R0403].
- AISI 304 stainless in sheet bending about 1410 to 1552 MPa in the cited data [^R0392]; about 1275 MPa in worked examples [^R0403].
- Weldox 1100 fitted K about 2628 MPa with n about 0.15 [^R0392].
- Fitted K values of 635, 683, 721 and 754 MPa for steels 1 to 4 (SS304) [^R0397].
- Reference range runs from about 180 MPa (soft aluminum) to about 2070 MPa (heat-treated cobalt alloy); this range is cited in the summaries but not separately sourced in the fact notes.

### Temperature dependence
- S960MC: K falls from about 1230 MPa at room temperature to about 51 to 55 MPa at 800 to 900 °C [^R0212].
- S1100: K falls from about 1272 MPa at room temperature to about 57 MPa at 900 °C [^R0212].

### Influence on forming
- At constant n, changing K does not change wall thickness distribution or dome radius at a given dome height in VPB forming [^R0318].
- In an ANN sensitivity analysis K had the smallest influence on outputs, about 11.16% [^R0059].

# Equations
- $\sigma = K\varepsilon^{n}$ [^R0369][^R0576]: $\sigma$ true stress, $K$ strength coefficient (true stress at unit true strain), $\varepsilon$ true strain, $n$ strain hardening exponent.
- $K = \sigma_A / \varepsilon_A^{\,n}$ [^R0412]: $K$ from a single point A with true stress $\sigma_A$ and true strain $\varepsilon_A$.
- $\frac{1}{K}=\frac{1}{E}+\frac{1}{H}$ [^R0403]: here $K$ denotes a tangent modulus, $E$ Young's modulus, $H$ plastic modulus; this is a different quantity from the strength coefficient and the sources use the same symbol for it.

# Practical guidance
- Take K from full stress-strain data rather than a two-point evaluation when data are scarce [^R0412].
- Account for temperature: K drops sharply at elevated temperature (for example S960MC and S1100 above) [^R0212].

# Related concepts

- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [hollomon equation](/hardening_microstructure/hollomon-equation.md)
- [flow stress](/plasticity/flow-stress.md)
- [strain hardening index](/hardening_microstructure/strain-hardening-index.md)
- [true stress-strain curve](/hardening_microstructure/true-stress-strain-curve.md)
- [potential hardening model](/hardening_microstructure/potential-hardening-model.md)
- [hardening exponent](/hardening_microstructure/hardening-exponent.md)
- [springback](/springback_residual/springback.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [young's modulus](/plasticity/young-s-modulus.md)
- [plastic modulus](/plasticity/plastic-modulus.md)
- [true stress](/plasticity/true-stress.md)

[^R0059]: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models (2024), p. 19
[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 25
[^R0212]: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100) (2023), p. 25, 26, 52, 61
[^R0318]: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test (2004), p. 3
[^R0369]: Determination of Strain-hardening Exponent, n-value (Practical 5) (), p. 2, 3
[^R0392]: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet (2023), p. 4, 7, 8
[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 34
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 30, 31, 35
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 20, 21, 33
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2
