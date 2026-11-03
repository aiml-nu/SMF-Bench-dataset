---
type: Test Method
title: plane strain tension test
description: A tensile test on a wide, short sheet specimen that approximates plane strain by suppressing transverse (minor) strain, used to probe the yield surface.
tags:
- plane strain
- tensile test
- sheet metal
- yield surface
- hill's yield criterion
- anisotropy
aliases:
- plane-strain tension test
sources:
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
- id: R0579
  resource: /references/R0579.md
  title: 'Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The plane strain tension test loads a wide sheet specimen so that transverse contraction is suppressed and the minor strain is near zero. Increasing the width-to-gage-length ratio moves the strain state from uniaxial tension toward plane strain, although edge regions remain in uniaxial tension. The test is used to probe the yield surface and to determine Hill's M.[^R0579][^R0302]

# Key facts

### Geometry and strain state
- A large width-to-height (width-to-gage-length) ratio gives plane strain tension over most of the sample, with uniaxial conditions only near the edges.[^R0302]
- Increasing the width-to-gage-length ratio moves the strain state from uniaxial tension toward plane strain, but edge regions remain in uniaxial tension, which causes error.[^R0579]
- The plane-strain region is defined where |eps2/eps1| is below 0.2 and occupies about 80 percent of the specimen width.[^R0579]

### Specimen suitability
- Specimen B works well for steels (r about 1.5) but not for aluminum (r about 0.7).[^R0579]
- The H specimen was FEM-optimized for aluminum.[^R0579]

### Yield theory and hardening
- Plane-strain tests showed Hill's old yield theory is inconsistent with measured stress-strain curves, implying that isotropic hardening fails for aluminum.[^R0579]
- Steels show nearly identical hardening rates.[^R0579]

# Equations
- Hill's quadratic effective stress: $\bar{\sigma} = \left(\sigma_1^2 + \sigma_2^2 - \frac{2r}{1+r}\sigma_1\sigma_2\right)^{1/2}$, where $\bar{\sigma}$ is the effective stress, $\sigma_1$ and $\sigma_2$ are the principal stresses, and $r$ is the plastic strain ratio.[^R0579]

# Practical guidance
- Use a specimen geometry with a large width-to-gage-length ratio so that plane strain dominates the gage section.[^R0579][^R0302]
- Choose the specimen to match the material: specimen B suits steels with r about 1.5, while the H specimen (FEM-optimized) was designed for aluminum with r about 0.7.[^R0579]

# Related concepts

- [twente biaxial tester](/testing_characterisation/twente-biaxial-tester.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [circle grid strain measurement](/testing_characterisation/circle-grid-method.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)

[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 27
[^R0579]: Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 18, 19, 20, 21
