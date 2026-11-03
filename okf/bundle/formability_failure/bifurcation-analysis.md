---
type: Model
title: bifurcation analysis
description: Bifurcation analysis finds the point at which a homogeneous deformation state first admits a non-uniform mode such as diffuse necking or shear banding, used to predict localization onset strain.
tags:
- bifurcation
- necking
- shear band
- localization
- limit strain
- instability
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
- id: R0333
  resource: /references/R0333.md
  title: Survey of Some Recent Work on the Mechanics of Necking
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Bifurcation analysis identifies the stress or strain at which a homogeneous deformation state first admits a non-uniform mode, such as necking or a shear band. The Stören-Rice approach treats localized necking as a bifurcation from uniform deformation by checking the band condition over band angles. The notes also include a separate use of the term for fixed-point type changes in a PLC model, which is a different meaning and is kept distinct below.

# Key facts

### Necking and localization onset
- For a slender slab in plane strain tension with the lowest bifurcation stress, diffuse necking starts when the stress reaches the tangent modulus Et, and bifurcation is delayed only slightly beyond maximum load for small slenderness ratio gamma [^R0333]
- Bifurcation predictions for a tensile bar using a smooth yield surface are delayed only slightly beyond maximum load, even though the material shear modulus can be as large as 100 times the tangent modulus [^R0333]
- Bifurcation analysis gives only the strain at the onset of localization, not the final failure strain, because post-bifurcation localization may develop gradually [^R0333]

### Crystal plasticity
- For rate-independent crystal plasticity, bifurcation analysis gives limit strains at realistic strain levels in the biaxial stretching range [^R0055]
- Rate-dependent models do not predict bifurcation at realistic stress levels, because bifurcation is governed by elastic moduli [^R0055]

### Numerical procedure
- Band angles are scanned in 1 degree steps, and the first occurrence of zero determinant defines the limit strain [^R0055]

### Fixed-point stability (PLC model, different meaning)
- Within the bifurcation plane, fixed-point stability switches across curves where the trace or discriminant change sign; a unique fixed point exists for the autonomous system [^R0407]
- Increasing the characteristic time s = 1/strain-rate factor shrinks the unstable engineering strain-rate interval, while decreasing it expands the interval [^R0407]

# Equations
- Lowest diffuse necking bifurcation stress in slab plane strain tension: $\sigma/E_t = 1 + \frac{1}{3}\gamma^2 + \frac{7}{45}\gamma^4 + \ldots$, where $\sigma$ is the stress, $E_t$ is the tangent modulus, and $\gamma = \pi a_2/(2 a_1)$ is the slenderness ratio [^R0333]

# Related concepts

- [strain localization](/formability_failure/strain-localization.md)
- [imperfection analysis](/formability_failure/imperfection-analysis.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [necking](/formability_failure/necking.md)
- [tangent modulus](/hardening_microstructure/tangent-modulus.md)
- [shear band localization](/formability_failure/shear-band-localization.md)
- [constitutive law](/plasticity/constitutive-law.md)
- [temporal stability analysis of serrated curves](/process_design_simulation/temporal-stability-analysis-of-serrated-curves.md)
- [portevin-le chatelier effect](/hardening_microstructure/portevin-le-chatelier-effect.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 57, 58, 59
[^R0333]: Survey of Some Recent Work on the Mechanics of Necking (1979), p. 3, 4, 5, 7, 10
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 383, 384, 388
