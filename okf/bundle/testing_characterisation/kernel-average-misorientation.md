---
type: Property
title: kernel average misorientation
description: EBSD-derived local misorientation measure (kernel average misorientation) used as an indicator of slip activity, lattice curvature, GND density and local plastic strain.
tags:
- ebsd
- kam
- gnd
- misorientation
- plastic strain
- slip activity
sources:
- id: R0009
  resource: /references/R0009.md
  title: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation
- id: R0347
  resource: /references/R0347.md
  title: 'Mechanical and microstructural single-crystal Bauschinger effects: Observation of reversible plasticity in copper during bending'
- id: R0356
  resource: /references/R0356.md
  title: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Kernel average misorientation (KAM) is an EBSD-based measure of the average misorientation of a point relative to its neighbouring pixels or nearest neighbours. It is used as an indirect indicator of slip activity, local lattice curvature and geometrically necessary dislocation (GND) content. Notes describe it as an indicator of local plastic strain as well.

# Key facts

### Definition and computation
- KAM is the average misorientation of all neighbouring pixels below a set misorientation, usually 5 degrees [^R0405]
- KAM is computed from the misorientation of each EBSD point relative to its first, second and third nearest neighbours, with weighting per shell [^R0347]

### Physical meaning
- Lattice misorientation during deformation gives an indirect measure of slip activity and is easily measured by EBSD [^R0009]
- KAM captures local lattice curvature and therefore serves as an approximate measure of local GND content [^R0347]
- Deformation in ISF of AA5052 was heterogeneous, with orientation gradients inside grains accommodated by geometrically necessary dislocations [^R0405]

### Observed trends
- KAM rises with deformation level in AA5052 ISF [^R0405]
- At 3% strain prism grains show higher micro-texture variation than basal grains, so basal grains have a low KAM; at 6% strain basal grains fragment and their KAM rises while prism grains have low KAM [^R0009]
- In the reference and 2243 A·ms/mm2 samples local KAM values reached up to about 2 degrees, whereas the 6578 A·ms/mm2 sample mostly stayed below 0.8 degrees [^R0356]

# Equations
- Kernel average misorientation for a point: $\text{KAM} = \frac{1}{N}\sum_{i=1}^{N} \theta_i$, where $\theta_i$ is the misorientation between the point and its neighbour $i$ with $\theta_i$ below the threshold (usually 5 degrees), and $N$ is the number of such neighbours [^R0405]

# Practical guidance
- Use a misorientation threshold, usually 5 degrees, when computing KAM [^R0405]

# Related concepts

- [electron backscatter diffraction](/testing_characterisation/electron-backscatter-diffraction.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [geometrically necessary dislocation](/hardening_microstructure/geometrically-necessary-dislocation.md)
- [dislocation](/hardening_microstructure/dislocation.md)
- [grain orientation spread](/testing_characterisation/grain-orientation-spread.md)
- [grain boundary character distribution](/testing_characterisation/grain-boundary-character-distribution.md)

[^R0009]: Microstructure-texture-micro-strain evolution during tensile deformation of alpha+beta titanium alloy using in-situ Synchrotron X-ray diffraction and CPFEM simulation (2022), p. 2, 5
[^R0347]: Mechanical and microstructural single-crystal Bauschinger effects: Observation of reversible plasticity in copper during bending (2010), p. 3, 4
[^R0356]: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy (2022), p. 9
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 122, 123
