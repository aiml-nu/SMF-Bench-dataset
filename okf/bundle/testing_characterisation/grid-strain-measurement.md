---
type: Test Method
title: grid strain measurement
description: Experimental method that marks a grid or etched circles on a sheet surface and measures their deformed shape to determine local major and minor strains.
tags:
- strain measurement
- grid analysis
- circle grid
- true strain
- experimental method
- sheet metal
sources:
- id: R0059
  resource: /references/R0059.md
  title: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models
- id: R0568
  resource: /references/R0568.md
  title: Appendix A2 Large strains  an alternative  - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Grid strain measurement determines the local strain distribution on a sheet by marking a pattern on its surface and measuring the pattern after deformation. An orthogonal grid of equi-spaced lines or etched circles is used, and the deformed intersections or ellipse axes give major and minor strains. Measurements are taken from the deformed coordinates or from the ellipse dimensions.

# Key facts

### Pattern and layout
- An orthogonal grid of equi-spaced lines is marked on the sheet, and the intersections are measured after deformation to give the strain distribution over the part [^R0568].
- The method determines major and minor true strains from the deformed shape of etched circles on the sheet surface [^R0059].

### Calculation from coordinates
- Grid point coordinates are measured in a local frame whose first axis passes through the deformed point A' and whose axes lie in the plane of A' and the origin [^R0568].
- Components b11=ua^2, b12=ub*ua and b22=ub^2+vb^2 are computed from the measured coordinates and then give the principal large strains [^R0568].

### Calculation from circles
- Major and minor true strains are calculated as the natural logarithm of the ellipse axis length divided by the initial circle diameter [^R0059].

### Measurement practice
- Image processing software calibrated on a reference circle is used for the measurement [^R0059].
- The camera must view from the same distance each time for consistent measurement [^R0059].

# Equations
- Major true strain: $\varepsilon_1=\ln\frac{d_1}{d_0}$, where $d_1$ is the major ellipse axis and $d_0$ is the initial circle diameter [^R0059].
- Minor true strain: $\varepsilon_2=\ln\frac{d_2}{d_0}$, where $d_2$ is the minor ellipse axis and $d_0$ is the initial circle diameter [^R0059].
- Principal stretches follow from $\frac{b_{11}+b_{22}}{2}\pm\sqrt{\left(\frac{b_{11}-b_{22}}{2}\right)^2+b_{12}^2}$, where $(1+E_{1,2})^2$ are the eigenvalues of the b-components [^R0568]. The notes give no direct ratio form for $\frac{1+E_1}{1+E_2}$.

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [out-of-plane test](/testing_characterisation/out-of-plane-test.md)
- [large strain](/testing_characterisation/large-strain.md)
- [principal strain](/plasticity/principal-strain.md)

[^R0059]: Prediction of forming limit diagrams for steel sheets with an artificial neural network and comparison with empirical and theoretical models (2024), p. 8, 9
[^R0568]: Appendix A2 Large strains  an alternative  - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 4, 5
