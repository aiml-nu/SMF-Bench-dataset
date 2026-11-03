---
type: Property
title: equivalent strain
description: Scalar measure of plastic strain used to compare loading directions and strain paths on a common basis, derived from principal strains and a yield criterion.
tags:
- equivalent strain
- plastic strain
- yield criterion
- von mises
- forming limit
- strain path
sources:
- id: R0298
  resource: /references/R0298.md
  title: Comparison of nonlinear strain path correction models for the FLD characterization
- id: R0357
  resource: /references/R0357.md
  title: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Equivalent strain is a scalar measure of plastic strain. It is derived from the principal strains and a yield criterion, with the von Mises criterion as a common basis. It allows different loading directions and strain paths to be compared on a common basis and underlies path-independent forming limit representations [^R0298][^R0550][^R0357].

# Key facts

### Yield function and assumptions
- To compute equivalent strain and strain rate ratio, a yield function must be assumed; von Mises and Hill normal anisotropy criteria are commonly used [^R0298].
- When isotropic hardening is used and plane stress holds, equivalent strain based and stress based forming limit diagrams contain the same information [^R0298].

### Plane strain and strain rate
- Under plane strain, the equivalent strain rate is computed from the two principal strain rates as the square root of two thirds times the root of the sum of their squares [^R0550].
- The equivalent plastic strain rate equals the equivalent strain rate under the convected derivative [^R0550].
- For plane strain, the equivalent strain integrates the equivalent strain rate over time [^R0550].

### Strain path dependence
- For a planar strain path, the equivalent strain depends on the path angle to RD through the factor (2/3)(2 + sin^2 alpha), under the incompressibility assumption [^R0357].

# Equations
- Stress ratio under von Mises and plane stress ($\sigma_3 = 0$): $\alpha = \frac{1+2\beta}{2+\beta} = \sigma_2/\sigma_1$, where $\beta = d\epsilon_2 / d\epsilon_1$ is the strain ratio [^R0298].
- Stress triaxiality under von Mises and plane stress: $\eta = \frac{1}{\sqrt{3}}\frac{1+\beta}{\sqrt{1+\beta+\beta^2}} = \sigma_{mean}/\sigma_{eq}$, a function of the strain ratio $\beta$ [^R0298].
- Equivalent strain rate from principal strain rates: $\xi_{eq}=\sqrt{\frac{2}{3}}\sqrt{\xi_1^2+\xi_2^2}$, where $\xi_1$ and $\xi_2$ are the principal strain rates [^R0550].

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [strain path correction](/formability_failure/strain-path-correction.md)
- [hardening law](/hardening_microstructure/hardening-law.md)
- [strain path](/formability_failure/strain-path.md)
- [strain-hardening viscoplasticity](/rate_temperature/strain-hardening-viscoplasticity.md)
- [neutral line](/plasticity/neutral-line.md)

[^R0298]: Comparison of nonlinear strain path correction models for the FLD characterization (2025), p. 2, 5
[^R0357]: Prediction of the influence of strain magnitude and strain path on the resulting microstructure and post-forming mechanical behavior of RA containing high formability steels (2023), p. 34
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 25
