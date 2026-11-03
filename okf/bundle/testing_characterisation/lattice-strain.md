---
type: Property
title: lattice strain
description: Lattice strain is the fractional change in spacing of a given {hkl} crystal plane family relative to its unstressed spacing, used to infer stress in diffraction measurements.
tags:
- lattice strain
- diffraction
- neutron diffraction
- x-ray diffraction
- intergranular stress
- elastic modulus
sources:
- id: R0013
  resource: /references/R0013.md
  title: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells
- id: R0315
  resource: /references/R0315.md
  title: Understanding the Effect of Residual Stresses on Surface Integrity and How to Measure Them by a Non-Destructive Method
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Lattice strain is the fractional change in the interplanar spacing d of a given {hkl} crystal plane family relative to the unstressed spacing. It is measured by diffraction, most notably neutron diffraction, and in x-ray measurement it is converted to stress. Comparing measured lattice strains with the ideal elastic response reveals intergranular stress.

# Key facts

### Definition and measurement
- Lattice strain is the fractional change in lattice spacing d, and this strain is the quantity from which stress is calculated [^R0315].
- Strain is measured in crystal lattice planes of a given {hkl} family, typically by neutron diffraction [^R0013].

### Ideal elastic behaviour and intergranular stress
- Ideal elastic lattice strain equals the macro stress divided by the elastic modulus of the {hkl} family [^R0013].
- Deviation of measured lattice strain from this ideal elastic line indicates intergranular stress and strain [^R0013][^R0013].

### Grain selection for family averages
- Grains are included in a family average only if the {hkl} normal lies within plus or minus 7.5 degrees of the diffraction vector [^R0013].

### Unstressed reference spacing
- The unstressed lattice spacing d0 cannot be measured non-destructively [^R0315].
- d0 can be approximated by the spacing at a reference orientation without significant error in the strain [^R0315].

# Equations
- Ideal elastic lattice strain: $\varepsilon_{hkl}=\frac{\sigma}{E_{hkl}}$ [^R0013], where $\varepsilon_{hkl}$ is the lattice strain of the {hkl} family, $\sigma$ is the macro stress, and $E_{hkl}$ is the elastic modulus of the {hkl} family.

# Practical guidance
- Approximate the unstressed spacing d0 by the spacing at a reference orientation, since this introduces no significant error in the strain [^R0315].
- Include only grains whose {hkl} normal lies within plus or minus 7.5 degrees of the diffraction vector in a family average [^R0013].

# Related concepts

- [creep inhomogeneity](/hardening_microstructure/creep-inhomogeneity.md)
- [elastic follow-up](/rate_temperature/elastic-follow-up.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [x-ray diffraction residual stress measurement](/testing_characterisation/x-ray-diffraction-residual-stress-measurement.md)
- [sin squared psi method](/testing_characterisation/sin2psi-method.md)

[^R0013]: Microstructure-informed, predictive crystal plasticity finite element model of fatigue-dwells (2020), p. 21, 22, 23
[^R0315]: Understanding the Effect of Residual Stresses on Surface Integrity and How to Measure Them by a Non-Destructive Method (2008), p. 2, 11
