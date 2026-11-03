---
type: Property
title: initial imperfection
description: Initial thickness or strength inhomogeneity in a sheet that triggers localized necking in forming limit models such as MK, with larger imperfections lowering limit strains.
tags:
- forming limit
- necking
- imperfection
- MK model
- thickness inhomogeneity
sources:
- id: R0285
  resource: /references/R0285.md
  title: Plastic Instability of Sheet Metals under Simple and Complex Strain Paths
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
An initial imperfection is a thickness or strength inhomogeneity in the sheet that triggers localized necking in the Marciniak-Kuczynski (MK) model. It is represented by the factor f0, defined as the ratio of initial thickness in the groove region to that in the homogeneous region. It cannot be measured directly in physical experiments and is therefore fitted.[^R0285][^R0406]

# Key facts

### Definition and measurement
- The initial imperfection is defined as the ratio of initial thickness in the groove region to that in the homogeneous region.[^R0285]
- The strength of the initial imperfection cannot be measured directly in physical experiments and is instead fitted.[^R0406]
- As an example, f0 was adjusted so that predicted plane-strain limit strains match experiments, giving 0.999 for FC and 0.996 for VPSC in DQ steel.[^R0406]

### Effect on limit strains
- Predicted limit strains are very sensitive to the size of the initial geometric heterogeneity.[^R0285]
- Large initial defects are more detrimental for linear positive strain ratios and for uniaxial followed by biaxial stretching.[^R0285]
- Smaller imperfections (f0 closer to 1) give larger forming limit strains.[^R0406]

# Equations
- $f_0 = t_{\text{groove}} / t_{\text{homogeneous}}$, where $f_0$ is the initial imperfection factor, $t_{\text{groove}}$ is the initial thickness in the groove region and $t_{\text{homogeneous}}$ is the initial thickness in the homogeneous region.[^R0285]

# Practical guidance
- Because f0 cannot be measured directly, fit it so that predicted plane-strain limit strains match experimental values.[^R0406]

# Related concepts

- [marciniak kuczynski theory](/formability_failure/marciniak-kuczynski-theory.md)
- [localized necking](/formability_failure/localized-necking.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0285]: Plastic Instability of Sheet Metals under Simple and Complex Strain Paths (1984), p. 7, 9
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 200, 218
