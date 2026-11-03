---
type: Property
title: minor strain
description: Minor strain is the smaller principal in-plane strain of a formed sheet, which together with major strain defines the local strain state and can indicate compression-driven surface defects.
tags:
- minor strain
- principal strain
- strain state
- sheet metal forming
- surface defects
- springback
sources:
- id: R0300
  resource: /references/R0300.md
  title: Path-dependent plasticity and 3D discrete forming
- id: R0519
  resource: /references/R0519.md
  title: Area of interest algorithm for surface deflection areas
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Minor strain is the smaller of the two principal in-plane strains in a formed sheet. It is paired with major strain to define the strain state at a point. Negative values indicate compression, which can drive surface defects.

# Key facts

### Surface defect indication
- A negative minor strain can indicate a surface defect such as a sink mark; the user must manually set fringe scale limits to highlight such areas. [^R0519]
- Analysing minor strain alone gives a coarse area of interest but needs additional geometric information such as local topology. [^R0519]

### Measurement and use
- Minor strain is measured together with major strain by photogrammetry to determine the strain state during each forming step. [^R0300]
- Normalised differences of minor strain before and after springback are used as machine learning input, because springback results alone are insufficient for defect detection. [^R0519]

# Related concepts

- [major strain](/plasticity/major-strain.md)
- [photogrammetry strain measurement](/testing_characterisation/photogrammetry-strain-measurement.md)
- [sink mark](/quality_defects/sink-mark.md)
- [springback](/springback_residual/springback.md)
- [gradient of minor strain](/formability_failure/gradient-of-minor-strain.md)
- [hessian matrix of minor strain](/formability_failure/hessian-matrix-of-minor-strain.md)

[^R0300]: Path-dependent plasticity and 3D discrete forming (2005), p. 1, 3
[^R0519]: Area of interest algorithm for surface deflection areas (2024), p. 4, 6
