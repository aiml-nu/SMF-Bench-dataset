---
type: Property
title: uniform elongation
description: Uniform elongation is the engineering strain at maximum tensile load, marking the onset of diffuse necking and the limit of uniform plastic deformation.
tags:
- uniform elongation
- necking
- tensile test
- strain hardening
- formability
- sheet metal
sources:
- id: R0052
  resource: /references/R0052.md
  title: 'Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach'
- id: R0109
  resource: /references/R0109.md
  title: Strengthening nanostructured metals through dynamic recovery
- id: R0212
  resource: /references/R0212.md
  title: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100)
- id: R0297
  resource: /references/R0297.md
  title: Nonlinear Strain Paths (A/SP 061, Project LM064)
- id: R0327
  resource: /references/R0327.md
  title: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0423
  resource: /references/R0423.md
  title: Tensile deformation behavior of aluminum alloys at warm forming temperatures
- id: R0448
  resource: /references/R0448.md
  title: Global vs Local Formability (AHSS Application Guidelines)
- id: R0508
  resource: /references/R0508.md
  title: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Uniform elongation is the engineering strain reached at maximum tensile load, before diffuse necking begins under uniaxial tension. It marks the limit of uniform plastic deformation and is usually reported as a percentage. It is commonly estimated at maximum engineering stress or by the Considere criterion.[^R0109][^R0052][^R0327]

# Key facts

### Definition and estimation
- Uniform elongation is the elongation at maximum load; the difference between total and uniform elongation is an important indicator for most materials.[^R0412]
- It measures resistance to local necking and corresponds to the global formability limit in a tensile test.[^R0448]
- It can be estimated at maximum stress on the engineering stress-strain curve or by the Considere criterion, where true stress equals the hardening rate.[^R0109]
- For a power-law hardening model the uniform elongation term equals the n-value; for steels it is approximately equal to n.[^R0508][^R0327]

### Reported values
- Uniform elongation was 22 % for DX54D at 0.8 mm and 2.0 mm, 11 % for DP800 at 1.0 mm and 17 % for AA6016 at 1.0 mm.[^R0052]
- DP800 (1.0 mm) had a yield strength of 580.2 MPa and tensile strength of 872.4 MPa, indicating a high-strength steel.[^R0052]
- S960MC showed uniform elongation of about 0.030 at room temperature, about 0.115 at 900 °C, and a dip to about 0.022 at 500 °C.[^R0212]
- S1100 showed uniform elongation of about 0.061 at room temperature and about 0.106 at 900 °C.[^R0212]
- Uniform elongation of aluminum sheet is higher than that of steel, while its local elongation is very small.[^R0327]

### Influencing factors
- In nanostructured aluminum, lowering strain rate or raising temperature decreases flow stress and increases hardening, shifting the Considere intersection to larger strain.[^R0109]
- Miniature sample geometry mainly changes total elongation, with only minor changes in uniform elongation.[^R0109]
- In some 5xxx alloys uniform elongation increases with temperature, because the highly work hardened cold rolled state recovers dynamically at elevated temperature.[^R0423]
- The reported trend with temperature is not monotonic for cold worked tempers because of dynamic recovery; values vary irregularly with temperature.[^R0423]
- Uniform elongation dominates gross plasticity at lower temperatures and/or higher strain rates.[^R0423]
- After 15 percent pre-strain along rolling, a DDQ steel showed excessively low uniform elongation in the transverse tensile test, and the 0.2 percent offset yield was problematic.[^R0297]

### Relation to bendability
- Uniform elongation has a strong positive effect on bend angle but a negative effect on plane strain fracture strain at fixed bend severity, indicating a trade-off.[^R0508]
- Lower n of the same grade generally improves local formability.[^R0508]

# Equations
- $\epsilon_u = n$: uniform strain for steels obeying power-law hardening, where $\epsilon_u$ is uniform strain and $n$ is the strain hardening exponent (approximation for steels).[^R0327]
- $\varepsilon_u=\ln\left[1+\frac{UE}{100}\right]$: tensile uniform strain from uniform elongation, where $UE$ is uniform elongation in percent.[^R0508]

# Practical guidance
- Uniform elongation sets the permissible homogeneous strain in sheet before local thinning.[^R0327]
- When selecting material for bending, a trade-off exists: higher uniform elongation improves bend angle but may reduce plane strain fracture strain, and lower n of the same grade generally improves local formability.[^R0508]

# Related concepts

- [necking](/formability_failure/necking.md)
- [total elongation](/formability_failure/total-elongation.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [tensile strength](/plasticity/tensile-strength.md)
- [yield strength](/plasticity/yield-strength.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [dynamic recovery](/hardening_microstructure/dynamic-recovery.md)
- [tensile test at elevated temperature](/testing_characterisation/tensile-test-at-elevated-temperature.md)
- [prestrain](/hardening_microstructure/prestrain.md)
- [stretch forming](/plasticity/stretch-forming.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [formability](/formability_failure/formability.md)

[^R0052]: Unsupervised Deep Learning for Advanced Forming Limit Analysis in Sheet Metal: A Tensile Test-Based Approach (2023), p. 3
[^R0109]: Strengthening nanostructured metals through dynamic recovery (2025), p. 8, 9
[^R0212]: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100) (2023), p. 47, 58
[^R0297]: Nonlinear Strain Paths (A/SP 061, Project LM064) (2012), p. 12
[^R0327]: Mechanical Metallurgy of Flat-Rolled Metal Products (Chapter 1) in Handbook of Metalforming Processes (1999), p. 42, 43
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 17
[^R0423]: Tensile deformation behavior of aluminum alloys at warm forming temperatures (2003), p. 3, 4
[^R0448]: Global vs Local Formability (AHSS Application Guidelines) (2021), p. 4
[^R0508]: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels (2023), p. 14, 18
