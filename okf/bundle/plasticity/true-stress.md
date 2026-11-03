---
type: Property
title: true stress
description: True stress is the load divided by the instantaneous cross-sectional area, the basic stress measure for plastic deformation and metal forming.
tags:
- stress
- plasticity
- metal forming
- true stress
- large strain
- tensile test
sources:
- id: R0124
  resource: /references/R0124.md
  title: 'Plane Stress vs Plane Strain: What They Are & When to Use'
- id: R0128
  resource: /references/R0128.md
  title: 'Mechanical Performance: States of Stress (Unit 4)'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0334
  resource: /references/R0334.md
  title: Necking and Fracture during Tensile Testing
- id: R0335
  resource: /references/R0335.md
  title: Condition for transition to an unstable state (necking) of a specimen in tension
- id: R0367
  resource: /references/R0367.md
  title: Strain Hardening Exponent for 17-4 PH Stainless Steel (BDX-613-577)
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0556
  resource: /references/R0556.md
  title: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
True stress is the applied force divided by the current (instantaneous) cross-sectional area of the specimen. It is the preferred stress measure for plastic deformation because the area changes are large, whereas nominal stress uses the initial area. True stress is the basic stress measure used in forming analysis and gives a more accurate material response at large strains.[^R0317][^R0334][^R0412]

# Key facts

### Definition and comparison with nominal stress
- True stress is force divided by the actual instantaneous area; nominal stress uses the initial area, and the two differ little in elastic deformation.[^R0317]
- Because the current area is smaller than the original area after plastic strain, true stress exceeds nominal stress.[^R0334][^R0556]
- During a tensile test, true stress is greater than engineering stress because the cross-sectional area diminishes.[^R0556]
- During necking, true stress increases because the cross-sectional area decreases while engineering stress falls.[^R0124]

### Why it matters
- True stress is more important than engineering stress for highly deformable materials such as plastics and metals undergoing large strains, where necking occurs.[^R0124]
- True stress-strain curves give the fundamental plasticity and failure characteristics of a material, whereas nominal curves do not.[^R0334]
- True stress is based on the instantaneous cross-sectional area, so it is more meaningful than engineering stress for plastic deformation.[^R0128]

### Validity and measurement
- Conversions between true and nominal values are valid only when stress and strain are homogeneous in the gauge length; this is not the case after necking begins.[^R0334]
- Conversion from engineering stress holds for plastic deformation because volume is constant.[^R0556]
- True stress versus true strain curves are obtained by recording load, thickness and width throughout a tensile test to failure so that the instantaneous area is known.[^R0367]
- The instantaneous area can be found from constant volume (A0 l0 = A l) and the current gauge length, so true stress can be obtained from the tensile rising curve assuming constant volume.[^R0412][^R0556]
- Logarithmic strain is used with true stress for deformations above about twenty percent.[^R0335]

# Equations
- $\sigma = \frac{F}{A}$: true stress, where $F$ is the applied load and $A$ is the instantaneous cross-sectional area.[^R0124][^R0317]
- $\sigma_{nom} = \frac{F}{A_0}$: nominal stress, where $A_0$ is the initial area.[^R0317]
- $\sigma_T = \sigma_E(\varepsilon_E + 1)$: true stress from engineering stress $\sigma_E$ and engineering strain $\varepsilon_E$; valid before necking.[^R0128]
- $\sigma_T = \frac{P}{A_i}$: true stress, where $P$ is the load and $A_i$ the instantaneous area.[^R0128]
- $A_0 l_0 = A l$: constant volume, where $l_0$ is the initial gauge length and $l$ the current gauge length.[^R0412]
- $e_T = \ln(1+e_N)$: logarithmic strain from nominal strain $e_N$; $e_T$ is smaller than $e_N$.[^R0334]
- $\sigma = \sigma_{eng.}\left(1+\frac{e_{eng.}}{100}\right)$: true stress from engineering stress and engineering strain in percent.[^R0556]

# Related concepts

- [true strain](/plasticity/true-strain.md)
- [engineering stress](/plasticity/engineering-stress.md)
- [necking](/formability_failure/necking.md)
- [tensile test](/testing_characterisation/tensile-test.md)
- [flow stress](/plasticity/flow-stress.md)
- [nominal stress](/plasticity/nominal-stress.md)
- [constitutive law](/plasticity/constitutive-law.md)
- [work hardening](/hardening_microstructure/work-hardening.md)
- [strain hardening exponent](/hardening_microstructure/strain-hardening-exponent.md)
- [volume constancy](/plasticity/volume-constancy.md)
- [constant volume assumption](/testing_characterisation/constant-volume-assumption.md)

[^R0124]: Plane Stress vs Plane Strain: What They Are & When to Use (2025), p. 8
[^R0128]: Mechanical Performance: States of Stress (Unit 4) (), p. 7, 9
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 54
[^R0334]: Necking and Fracture during Tensile Testing (2020), p. 3
[^R0335]: Condition for transition to an unstable state (necking) of a specimen in tension (2018), p. 2
[^R0367]: Strain Hardening Exponent for 17-4 PH Stainless Steel (BDX-613-577) (1971), p. 15, 18
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 34
[^R0556]: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 5, 6
