---
type: Defect
title: spring-back
description: Elastic recovery of a formed sheet after the forming load is removed, changing the final shape and bend angle so it must be compensated.
tags:
- springback
- sheet metal
- elastic recovery
- residual stress
- bending
- simulation
sources:
- id: R0153
  resource: /references/R0153.md
  title: Die shape design optimization of sheet metal stamping process using meshfree method
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Spring-back is the elastic recovery of a formed sheet after the forming load is removed. It changes the final part shape and residual stress, and changes the final bend angle, so it must be compensated in tool design. Its magnitude depends on process and geometry.

# Key facts

### Prediction and simulation
- Spring-back is only predicted when the process is simulated with a Lagrangian (updated) formulation; the flow formulation that ignores elastic deformation cannot compute residual stress or spring-back. [^R0153]

### Observed magnitude and location
- In the example, after a 70 MPa pressure was removed, spring-back was about 0.56 cm at the lower-left corner of the workpiece. [^R0153]
- Larger spring-back occurred around concave regions. [^R0153]

### Tool and process effects
- Spring-back in polymer-tool V-bending includes additional effects from elastic deflection of the tool. [^R0550]
- Groove pressing angular changes are influenced by spring-back combined with groove height. [^R0550]

# Practical guidance
- Spring-back must be compensated in tool design because it changes the final bend angle. [^R0550]

# Related concepts

- [elastoplasticity finite deformation](/plasticity/elastoplasticity-finite-deformation.md)
- [die shape design optimization](/process_design_simulation/die-shape-design-optimization.md)
- [residual stress](/springback_residual/residual-stress.md)
- [V-bending](/springback_residual/v-bending.md)
- [polymer tool](/tooling_equipment/polymer-tool.md)

[^R0153]: Die shape design optimization of sheet metal stamping process using meshfree method (2001), p. 2, 15, 16
[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 94
