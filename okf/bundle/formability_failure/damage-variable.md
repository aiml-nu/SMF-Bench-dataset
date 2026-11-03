---
type: Property
title: damage variable
description: Internal scalar (or tensor) variable in continuum damage mechanics that quantifies micro-crack and cavity density and the resulting reduction of load-carrying area.
tags:
- damage mechanics
- damage variable
- effective stress
- continuum damage
- sheet metal forming
- anisotropic damage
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
The damage variable is an internal variable that measures the reduction of load-carrying area caused by microcracks and cavities. In Kachanov-type scalar continuum damage mechanics it lies between 0 and 1 and evolves with plastic strain. More general formulations use a second-order tensor to describe anisotropic damage, with a thermodynamic force conjugate to it.

# Key facts

### Definition and interpretation
- Kachanov's scalar damage variable lies between 0 and 1 and is interpreted as the effective (net) area reduction caused by microcracks and microcavities [^R0407]
- The damage variable d equals one minus the net area ratio and represents the relative area of cracks and cavities cut by a plane normal to the loading direction [^R0407]
- Damage is an internal variable quantifying micro-defect density; it may be scalar (D) or a second-order tensor describing anisotropic damage, with a damage thermodynamic force conjugate to it [^R0407]

### Effect on stress
- Under uniaxial tension the effective stress is the Cauchy stress divided by one minus the damage variable, so damage amplifies the stress carried by the remaining area [^R0407]
- Stress in the damaged model is computed with the effective stress concept [^R0055]

### Model-specific forms
- In the Ekh et al. model the scalar damage parameter is taken as beta equal to 1 minus d, and rate-dependent viscoplastic models are used for small deformations [^R0407]
- Anisotropic damage is represented by a symmetric second-order damage tensor whose effect depends on the slip systems activated [^R0407]
- In the isotropic damage reduction the damage tensor becomes a scalar factor j = 1 - d multiplying the deformation-like tensor [^R0407]

### Evolution and failure
- In the coupled damage-plasticity model, damage begins to evolve when the isotropic hardening variable reaches a threshold parameter pD, which is set to 0 for the aluminium alloys studied [^R0055]
- The scalar damage variable evolves with plastic strain, and failure is taken when it reaches 1 (source summary; the notes give no further detail on this criterion beyond the threshold initiation above, and the summary is not separately footnoted)

# Equations
- Effective stress: $\tilde{\sigma}=\frac{\sigma}{1-d}$ where $\tilde{\sigma}$ is the effective stress, $\sigma$ the Cauchy stress and $d$ the scalar damage variable [^R0407]
- Net area reduction: $\chi=\frac{\tilde{A}(n)}{A(n)}$ where $\chi$ is the ratio of effective load-carrying area to nominal section area for normal $n$, $\tilde{A}(n)$ the effective area, $A(n)$ the nominal area; $d=1-\chi$ [^R0407]
- Damage tensor: $\bar{d}=F_d F_d^T$ where $\bar{d}$ is the damage tensor and $F_d$ the deformation-like damage tensor [^R0407]

# Practical guidance
- For the aluminium alloys studied in the coupled damage-plasticity model, the damage initiation threshold pD is set to 0 [^R0055]

# Related concepts

- [continuum damage mechanics](/formability_failure/continuum-damage-mechanics.md)
- [forming limit diagram at fracture](/formability_failure/forming-limit-diagram-at-fracture.md)
- [nakajima test](/testing_characterisation/nakazima-test.md)
- [effective stress](/plasticity/effective-stress.md)
- [void volume fraction](/formability_failure/void-volume-fraction.md)
- [anisotropic damage](/formability_failure/anisotropic-damage.md)
- [total dislocation density](/hardening_microstructure/total-dislocation-density.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 46, 53
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 318, 321, 322, 335
