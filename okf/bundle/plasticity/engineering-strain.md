---
type: Property
title: engineering strain
description: Engineering strain is the change in length divided by the original length, often reported as percentage extension.
tags:
- strain
- engineering strain
- small displacement
- sheet metal
- deformation
- extensometer
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0128
  resource: /references/R0128.md
  title: 'Mechanical Performance: States of Stress (Unit 4)'
- id: R0504
  resource: /references/R0504.md
  title: 'ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Engineering strain is the change in length of a specimen or element divided by its original length. Under small displacements and rotations it is linearised and expressed as spatial derivatives of the displacement components. When measured with an extensometer it is reported as percentage extension, commonly called engineering strain.[^R0077][^R0128][^R0504]

# Key facts
### Definition and measurement
- Average linear strain is the change in length over the original length.[^R0128]
- Percentage extension e is the extension divided by the extensometer gauge length, expressed as a percentage, and is commonly called engineering strain.[^R0504]

### Small-displacement kinematics
- Under small displacements and rotations, normal strains are the spatial derivatives of displacement components, for example epsilon_x = du/dx.[^R0077]
- Engineering shear strain gamma_xy is twice the tensor shear strain epsilon_xy, which is half the sum of cross derivatives of displacement.[^R0077]

# Equations
- Tensor shear strain in the xy plane: $\varepsilon_{xy} = \frac{1}{2}\left(\frac{\partial u}{\partial y} + \frac{\partial v}{\partial x}\right)$, where $u$ and $v$ are displacements in the x and y directions.[^R0077]
- Engineering strain: $\varepsilon_E = (L - L_o)/L_o$, where $L$ is the current length and $L_o$ is the original length.[^R0128]
- Percentage extension (engineering strain): $e = \frac{\Delta L_e}{L_e} \times 100\%$, where $e$ is the percentage extension, $\Delta L_e$ is the extension and $L_e$ is the extensometer gauge length.[^R0504]

# Related concepts

- [green-lagrange strain](/plasticity/green-lagrange-strain.md)
- [strain invariant](/plasticity/strain-invariant.md)
- [true strain](/plasticity/true-strain.md)
- [extensometer](/testing_characterisation/extensometer.md)
- [engineering stress](/plasticity/engineering-stress.md)
- [percentage elongation after fracture](/formability_failure/percentage-elongation-after-fracture.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 208
[^R0128]: Mechanical Performance: States of Stress (Unit 4) (), p. 6, 9
[^R0504]: ISO 6892-1:2019 Metallic materials — Tensile testing — Part 1: Method of test at room temperature (2019), p. 3
