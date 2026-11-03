---
type: Property
title: principal strain
description: Principal strains are the maximum and minimum normal strains at a point, acting on planes of zero shear strain, used to analyse sheet deformation.
tags:
- principal strain
- mohr circle
- membrane strain
- sheet metal forming
- strain analysis
- grid measurement
sources:
- id: R0071
  resource: /references/R0071.md
  title: Strain Transformation equations
- id: R0321
  resource: /references/R0321.md
  title: Introduction to Sheet Metal Forming Processes
- id: R0568
  resource: /references/R0568.md
  title: Appendix A2 Large strains  an alternative  - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Principal strains are the maximum and minimum normal strains at a point, found on planes where the shear strain is zero. In sheet forming they are the membrane principal strains e1 and e2 used to analyse deformation. They can be obtained from Cartesian large strain components or from grid measurements [^R0071][^R0321][^R0568].

# Key facts
- Principal normal strains are the average strain plus or minus the radius of the Mohr's circle formed by the strain components [^R0071].
- The maximum and minimum principal shear strains have equal magnitude and opposite sign, and are oriented at 45 degrees to the principal normal strain directions [^R0071].
- Analysis of sheet deformation is often based on the two principal membrane strains; the maximum principal strain is usually positive, so only part of the strain plane is considered [^R0321].
- Deformation data can come from FE simulation or from grid measurements [^R0321].
- For a non-principal orthogonal line pair, the Cartesian large strain components determine the principal large strains via a Mohr circle transformation [^R0568].
- In a worked exercise, a measured grid gave principal large strains of 0.30 and -0.15, with principal axes at 30 degrees to the original grid axis [^R0568][^R0568].

# Equations
- Principal normal strains: $\varepsilon_{1,2}=\frac{\varepsilon_x+\varepsilon_y}{2}\pm\sqrt{\left(\frac{\varepsilon_x-\varepsilon_y}{2}\right)^2+\left(\frac{\gamma_{xy}}{2}\right)^2}$, where $\varepsilon_1$ and $\varepsilon_2$ are the maximum and minimum normal strains, $\varepsilon_x,\varepsilon_y$ are normal strains in the x and y directions, and $\gamma_{xy}$ is the shear strain [^R0071].
- Maximum in-plane shear strain: $\gamma_{max}=\sqrt{(\varepsilon_x-\varepsilon_y)^2+\gamma_{xy}^2}$, where the minimum has the same magnitude with negative sign [^R0071].

# Related concepts

- [strain transformation](/plasticity/strain-transformation.md)
- [mohr circle for strain](/plasticity/mohr-circle-for-strain.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [large strain](/testing_characterisation/large-strain.md)
- [mohr circle of strain](/testing_characterisation/mohr-circle-of-strain.md)

[^R0071]: Strain Transformation equations (), p. 4, 5
[^R0321]: Introduction to Sheet Metal Forming Processes (2001), p. 13
[^R0568]: Appendix A2 Large strains  an alternative  - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4, 6, 7, 8
