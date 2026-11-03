---
type: Property
title: void volume fraction
description: Void volume fraction f is the ratio of microvoid volume to the representative volume element, a scalar porosity measure used as the key damage variable in Gurson-type ductile fracture models.
tags:
- void volume fraction
- porosity
- ductile fracture
- gurson model
- damage
- sheet metal forming
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0101
  resource: /references/R0101.md
  title: Influence of yield surface curvature on flow localization in dilatant plasticity
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The void volume fraction f is the measure of porosity in a porous plastic solid, defined as the ratio of microvoid volume to the representative volume element. It serves as the key scalar damage variable in Gurson-type ductile fracture models and as a damage variable in GTN-type models. It governs dilatant plastic behaviour and the onset of localization.

# Key facts

### Definition and role in damage models
- Void volume fraction is the key scalar damage in Gurson-type ductile fracture models [^R0407]
- The Gurson model, the first micromechanical model of ductile fracture, couples plastic deformation strongly with damage through the void volume fraction [^R0407]
- Used as a damage variable in GTN-type models and to locate maximum damage zones in tension tests [^R0055]

### Typical magnitude
- In practice f is typically small, below a few percent [^R0101]
- Void volume fractions for high quality materials are very small, and the void fraction needed for a given localization strain is strongly dependent on the yield surface curvature [^R0101]
- In some examples the initial void volume fraction for the isotropic hardening version was almost ten times that of the kinematic version for comparable localization strains [^R0101]

### Growth behaviour
- In the Gurson model f grows with the trace of the plastic strain rate as voids nucleate and expand [^R0407]
- The hardening law is tied to plastic work in the matrix by an energy balance [^R0407]

### Spatial distribution and tension-compression asymmetry
- In a porous matrix with tension-compression asymmetry, the maximum void volume fraction is at the specimen centre when the matrix tensile-to-compressive yield ratio is 1 or greater, or when it is only slightly below 1 (k=-0.355, sT/sC=0.81) [^R0055]
- Simulations were terminated at a maximum void volume fraction of about 15-17% to compare distributions [^R0055]

# Equations
- Gurson yield function: $\Phi=\frac{\sigma_{eq}^2}{\sigma_y^2}+2f\cosh\left(\frac{3}{2}\frac{\sigma_H}{\sigma_y}\right)-1-f^2=0$ where $\sigma_{eq}$ is the equivalent stress, $\sigma_y$ the matrix flow stress, $f$ the void volume fraction and $\sigma_H$ the mean stress [^R0407]
- Evolution of void volume fraction: $\dot f=(1-f)\,\mathrm{tr}\,\dot\varepsilon^p$ where $\dot f$ is the rate of void volume fraction, $\mathrm{tr}\,\dot\varepsilon^p$ the trace of the plastic strain rate and $(1-f)$ the matrix volume fraction, so voids grow in proportion to the matrix volume [^R0407]

# Practical guidance
- Void fractions needed for localization depend strongly on yield surface curvature, so the choice of hardening (isotropic versus kinematic) changes the required initial porosity by a large factor [^R0101]

# Related concepts

- [ductile fracture](/formability_failure/ductile-fracture.md)
- [gurson tvergaard needleman model](/formability_failure/gurson-tvergaard-needleman-model.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [gurson model](/formability_failure/gurson-model.md)
- [flow localization](/formability_failure/flow-localization.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [continuum damage mechanics](/formability_failure/continuum-damage-mechanics.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 37
[^R0101]: Influence of yield surface curvature on flow localization in dilatant plasticity (1985), p. 10
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 309, 319, 320
