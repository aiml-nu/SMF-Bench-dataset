---
type: Model
title: rigid-plastic model
description: A rigid-plastic model idealises sheet material as ignoring elastic strain, which suits plastic-dominated forming but cannot predict springback.
tags:
- rigid-plastic
- constitutive model
- springback
- drawbead
- sheet forming
- idealisation
aliases:
- rigid-plastic constitutive model
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The rigid-plastic model idealises sheet material by ignoring elastic strain and effects. It is an efficient formulation for plastic-dominated sheet forming, but it cannot predict springback. [^R0578]

# Key facts

### Efficiency and limitations
- Ignoring elastic effects improves computational efficiency because abrupt elastic transitions are avoided. [^R0578]
- Rigid-plastic programs cannot handle springback. [^R0578]
- Rigid-plastic programs can be inaccurate when very small strains dominate large sheet areas. [^R0578]

### Applicability to drawbead forces
- In drawbead bending, the lowest surface strain change was about 4% and the average about 2%. [^R0455]
- These values are far above the onset of plastic flow (about 0.1%). [^R0455]
- Because bending strain changes are much larger than yield strain, a rigid-plastic model is judged adequate for drawbead force calculations. [^R0455]

# Practical guidance
- Use a rigid-plastic model for plastic-dominated forming and drawbead force calculations, where strains are large compared with yield strain. [^R0455][^R0578]
- Do not rely on a rigid-plastic model where springback must be predicted, or where very small strains dominate large sheet areas. [^R0578]

# Related concepts

- [drawbead force](/tooling_equipment/drawbead-force.md)
- [elastic-plastic constitutive model](/springback_residual/elastic-plastic-constitutive-model.md)
- [springback](/springback_residual/springback.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 189
[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 5
