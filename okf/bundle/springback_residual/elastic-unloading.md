---
type: Phenomenon
title: elastic unloading
description: Elastic reversal of stress and strain when load or bending moment is removed after plastic deformation, producing springback and residual stress.
tags:
- springback
- residual stress
- elastic unloading
- bending
- necking
- stress reversal
sources:
- id: R0336
  resource: /references/R0336.md
  title: Analysis of necking based on a one-dimensional model
- id: R0563
  resource: /references/R0563.md
  title: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0572
  resource: /references/R0572.md
  title: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Elastic unloading is the elastic reversal of stress and strain that occurs when a load or bending moment is removed after plastic deformation. In a metal, stress decreases linearly with a stiff elastic response once the strain rate reverses. This reversal changes curvature and leaves residual stress, and it is the origin of springback [^R0336][^R0563][^R0572].

# Key facts
- A metal unloads with a stiff linear elastic response as soon as the stretch rate reverses, so it effectively behaves as rigid on unloading. Nonlinear elastic material, by contrast, unloads compliantly and returns stored energy [^R0336].
- Because the material becomes effectively rigid on unloading, Young's modulus has little influence on the necking response, except for very slender blocks and bars [^R0336].
- The stiff unloading response governs whether the neck stabilises [^R0336].
- Unloading after plastic bending causes springback and residual stresses in the sheet [^R0572].
- Residual stress after unloading from fully plastic bending is compressive at the outer surface and tensile at the inner surface [^R0563].
- Unloading from the fully plastic state is equivalent to adding an elastic stress distribution with a maximum value of $-\frac{3}{2}S$ at the outer fibre [^R0563].

# Equations
- $\dot{\sigma} = E\dot{\varepsilon}$: elastic unloading rate of true stress [^R0336]. Here $\dot{\sigma}$ is the true stress rate, $E$ is Young's modulus, $\dot{\varepsilon}$ is the strain rate, and the dot denotes an increment in time-independent plasticity.
- $\Delta\sigma_{1,max} = -\frac{3}{2}S$: change in outer fibre stress on unloading from a fully plastic moment [^R0563]. Here $S$ is the plane strain flow stress.

# Related concepts

- [springback](/springback_residual/springback.md)
- [residual stress](/springback_residual/residual-stress.md)
- [necking](/formability_failure/necking.md)
- [considere criterion](/formability_failure/considere-criterion.md)
- [young's modulus](/plasticity/young-s-modulus.md)
- [fully plastic moment](/plasticity/fully-plastic-moment.md)

[^R0336]: Analysis of necking based on a one-dimensional model (2016), p. 19
[^R0563]: 6 Bending of sheet - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 14
[^R0572]: Index - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 6
