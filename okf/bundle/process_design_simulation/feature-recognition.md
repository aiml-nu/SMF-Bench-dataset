---
type: Operation
title: feature recognition
description: Automatic identification of geometric shearing and sheet metal features from a CAD model to support process planning and cost estimation.
tags:
- feature recognition
- cad
- process planning
- sheet metal
- progressive die
- cost estimation
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0544
  resource: /references/R0544.md
  title: An Analytical Cost Estimation Approach for Generic Sheet Metal 3D Models
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Feature recognition is the automatic identification of geometric features from a CAD model, covering shearing features in 2D blank layouts and manufacturing features such as bends, louvres, dimples, flanges and embossing. The recognised features build feature models used for process planning and cost calculation. Its performance is limited by exhaustive searching of large geometric databases and by recognition algorithm failures.

# Key facts

### Limitations
- Feature recognition is a bottleneck because of exhaustive search of large geometric databases and failure of recognition algorithms [^R0402]
- Local features such as louvres are not well assessed by the current algorithm, which caused cost differences in the progressive-die case study [^R0544]

### Feature types
- Shearing features in 2D blank layouts can be classified as inside, boundary or outside operations and recognised for progressive die planning [^R0402]
- Extracted features include blank and local deformation features such as louvres, dimples, bends, flared holes and darts [^R0544]

### Attributes extracted
- Each recognised feature is recorded with size, perimeter, area and type, which are used for cost calculation [^R0544]

# Practical guidance
- Verify recognised local features such as louvres, since the current algorithm does not assess them well and cost estimates can differ as a result [^R0544]

# Related concepts

- [feature modelling](/process_design_simulation/feature-modelling.md)
- [knowledge-based system](/process_design_simulation/knowledge-based-system.md)
- [analytical cost estimation](/economics_sustainability/analytical-cost-estimation.md)
- [surface flattening](/process_design_simulation/surface-flattening.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 15, 16
[^R0544]: An Analytical Cost Estimation Approach for Generic Sheet Metal 3D Models (2019), p. 2, 6, 12, 13
