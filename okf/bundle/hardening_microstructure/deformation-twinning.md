---
type: Phenomenon
title: deformation twinning
description: Deformation twinning is a polar shear mechanism that reorients the crystal lattice by homogeneous shearing, becoming more prominent at high strain rates and competing with slip.
tags:
- deformation twinning
- shear
- dislocations
- strain rate
- grain size
- magnesium
sources:
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
- id: R0409
  resource: /references/R0409.md
  title: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Deformation twinning is a mechanism in which the matrix is homogeneously sheared by coordinated glide of partial dislocations with the same Burgers vector, one on each successive {111} plane, producing a twinned orientation [^R0373]. It is polar and shears in one sense only, giving sudden reorientation rather than gradual slip [^R0409]. Twinning competes with slip and becomes more frequent at high deformation speed and high strain rate [^R0374][^R0409]. It contributes to shock and impact deformation of hcp and bcc metals [^R0374].

# Key facts

### Mechanism and nucleation
- Twinning requires high dislocation density and high local stress; spontaneous twin formation is improbable because it requires very high stress [^R0373].
- Pile-up and glide mechanisms are supported by most evidence; deformation twins usually originate at grain boundaries or twin-matrix interfaces and can extend from grain boundary to grain boundary [^R0373].

### Strain rate and grain size
- Increasing the speed of deformation of polycrystalline magnesium increases the occurrence of deformation twinning [^R0374].
- The transition from slip to twinning occurs at smaller grain size for higher strain rates, similar to lowering test temperature [^R0374].
- The twinning stress depends strongly on grain size and the mechanism transitions to slip at larger grain size and lower strain rate [^R0374][^R0373].
- For iron, the twinning stress is athermal and follows a Hall-Petch type relation with a twinning constant of about 90 MPa mm^1/2 and a base stress of about 330 MPa [^R0374].

### Magnesium
- The common {10-12} tension twin in magnesium has a twinning shear of about 0.13, limiting maximum tensile strain accommodation to about 0.065 [^R0409].
- Twinning in magnesium is polar and gives limited strain and sudden reorientation [^R0409].

### Impact and shock
- In Taylor impact specimens of mild steel, impact-initiated deformation twins (Neumann bands) form in the harder region near the impact face [^R0374].
- Copper showed deformation twinning only at very high shock pressures, about 30 GPa for laser shocks and 55 to 60 GPa for plate impact, far above earlier twinning stress measurements [^R0374].

### Kinetics
- In Bouaziz's model the twin volume fraction F follows an exponential saturation in strain, with the twinning kinetic parameter m depending on stacking fault energy [^R0373].

# Equations
- $\sigma \approx \sigma_{0T} + k_T\, d^{-1/2}$, where $\sigma$ is the deformation twinning stress, $\sigma_{0T}$ is the base twinning stress, $k_T$ is the twinning constant, and $d$ is the grain size [^R0374].
- $\frac{dF}{d\epsilon}=\frac{1}{m}\,(1-F)\,\frac{1}{d}$ (simplified form of the Olson-Cohen style kinetics), where $F$ is the twin volume fraction, $\epsilon$ is strain, $m$ is the twinning kinetic parameter depending on stacking fault energy, and $d$ is grain size [^R0373]. The source gives this only in simplified form, so the exact expression should be checked against the original text.

# Practical guidance
- Twinning is favoured by high strain rate, large grain size, or low temperature in the sense of the slip-to-twinning transition noted above; slip dominates at larger grain size and lower strain rate [^R0374].

# Related concepts

- [grain size](/hardening_microstructure/grain-size.md)
- [shock induced plasticity](/hardening_microstructure/shock-induced-plasticity.md)
- [stacking fault energy](/hardening_microstructure/stacking-fault-energy.md)
- [twinning-induced plasticity](/hardening_microstructure/twinning-induced-plasticity.md)
- [adiabatic shear banding](/formability_failure/adiabatic-shear-banding.md)
- [taylor impact test](/testing_characterisation/taylor-impact-test.md)
- [non-basal slip](/plasticity/non-basal-slip.md)
- [schmid factor](/plasticity/schmid-factor.md)

[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 36, 37, 38, 39, 40
[^R0374]: High strain rate properties of metals and alloys (2008), p. 4, 16, 17
[^R0409]: Plastic anisotropy and the role of non-basal slip in magnesium alloy AZ31B (2005), p. 3
