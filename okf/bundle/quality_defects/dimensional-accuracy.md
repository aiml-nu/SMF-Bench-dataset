---
type: Property
title: dimensional accuracy
description: Dimensional accuracy is the conformity of an incrementally formed or hot/polymer formed part's geometry to its nominal target shape, affected mainly by springback and process parameters.
tags:
- dimensional accuracy
- incremental forming
- springback
- form accuracy
- tolerance
- process parameters
sources:
- id: R0146
  resource: /references/R0146.md
  title: Rapid Freeform Sheet Metal Forming Technology (RAFFT)
- id: R0351
  resource: /references/R0351.md
  title: Optimizing Blank Geometry for Die-less Hydroforming of Spherical Parts
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Dimensional accuracy describes how closely a formed part's geometry matches the nominal CAD or target shape. In incremental forming it is a key production metric, alongside surface finish and cycle time. It is degraded by springback, the pillow effect, tool deflection and thermal shrinkage, and is measured from sample point coordinates compared with the ideal geometry.

# Key facts

### Influencing factors
- Dimensional error at part corners increases with sheet thickness and forming depth [^R0405]
- Smaller tool diameter, smaller step size and higher spindle speed reduce dimensional error in single-point forming of Inconel 625 [^R0405]
- Dimensional accuracy in ISF is influenced by process parameters and by the spring back effect [^R0405]
- Geometric fidelity is degraded by springback, pillow effect, tool deflection and thermal shrinkage [^R0405]
- Heating a PMMA polymer sheet to a lower temperature is crucial for better dimensional accuracy [^R0405]

### Thermal behaviour
- Hot forming causes components to shrink on cooling, so slightly oversized geometry is designed to compensate [^R0405]

### Targets and metrics
- Production metrics for RAFFT include dimensional accuracy, surface finish and cycle time [^R0146]
- A bilateral profile tolerance of 1 mm was targeted for the demonstration parts [^R0146]

### Measurement
- Form accuracy was determined by coordinate measurement of sample points compared with an ideal circle, using least-squares circularity [^R0351]
- Deviation of formed sphere radius and roundness from the target is measured from sample point coordinates [^R0351]
- Latitudinal blank products were pre-calculated by finite element analysis to meet target dimensions, whereas meridional blank dimensions vary with the chosen axial ratio and material properties [^R0351]

# Practical guidance
- Use smaller tool diameter, smaller step size and higher spindle speed to reduce dimensional error in single-point forming [^R0405]
- Heat polymer sheets to a lower temperature for better dimensional accuracy [^R0405]
- Design hot-formed parts slightly oversized to compensate for shrinkage on cooling [^R0405]
- Pre-calculate latitudinal blank dimensions by finite element analysis to meet target dimensions [^R0351]

# Related concepts

- [springback](/springback_residual/springback.md)
- [pillow effect](/quality_defects/pillow-effect.md)
- [toolpath generation](/process_design_simulation/toolpath-generation.md)
- [latitudinal blank](/process_design_simulation/latitudinal-blank.md)
- [meridional blank](/process_design_simulation/meridional-blank.md)
- [circularity](/testing_characterisation/circularity.md)
- [step size](/process_design_simulation/step-size.md)
- [tool diameter](/tooling_equipment/tool-diameter.md)

[^R0146]: Rapid Freeform Sheet Metal Forming Technology (RAFFT) (), p. 1, 2
[^R0351]: Optimizing Blank Geometry for Die-less Hydroforming of Spherical Parts (2025), p. 7, 8
[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 64, 65, 66, 282
