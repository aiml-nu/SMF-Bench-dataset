---
type: Test Method
title: circle grid strain measurement
description: Method that measures surface strains by printing or etching circles of known diameter on a sheet and reading the deformed ellipse axes after forming.
tags:
- strain measurement
- circle grid
- forming limit
- sheet metal
- surface strain
- ellipse
aliases:
- circle grid method
- scribed circle grid measurement
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
- id: R0443
  resource: /references/R0443.md
  title: Formability and Damage in Electromagnetically Formed AA5754 and AA6111
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0579
  resource: /references/R0579.md
  title: 'Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The circle grid method measures surface strains on a formed sheet by applying a grid of circles of known initial diameter to the blank. After forming, the circles deform into ellipses, and the lengths of the major and minor axes are compared with the original diameter to give the major and minor strains. [^R0412][^R0579]

# Key facts

### Grid preparation
- Circle grids are printed on the sheet surface, simply by electrochemical etching, with a known initial diameter (example 2.5 mm). [^R0412]
- Grids of nominal 2.5 mm diameter were applied by electrochemical etching and strains were measured in the rolling direction with a digital grid system. [^R0443]
- Largest and transverse logarithmic strains in critical areas were measured with 6.4 mm diameter scribed circles, and for large panels 40 mm circles were also used. [^R0455]

### Strain interpretation
- Major and minor strains are obtained from the measured major and minor axes of the deformed ellipse relative to the initial circle diameter. [^R0412]
- A homogeneous deformation turns a circle into an ellipse whose axes d1 and d2 give the principal strains relative to original diameter d0. [^R0579]
- Under incompressibility the thickness strain equals minus the sum of the two in-plane principal strains. [^R0579]

# Equations
- True major and minor strains from the deformed ellipse axes: $\varepsilon_{major}=\ln(d_{major}/d_0)$ and $\varepsilon_{minor}=\ln(d_{minor}/d_0)$, where $d_{major}$ and $d_{minor}$ are the deformed axis lengths and $d_0$ is the initial circle diameter. The logarithmic form is the standard definition and is not stated explicitly in the source text. [^R0412]
- Principal natural strains: $\varepsilon_1=\ln(d_1/d_0)$, $\varepsilon_2=\ln(d_2/d_0)$, $\varepsilon_3=-\varepsilon_1-\varepsilon_2$, where $d_1$ and $d_2$ are the ellipse axes, $d_0$ is the original circle diameter, and $\varepsilon_3$ is the thickness strain under incompressibility. [^R0579]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [stretch forming](/plasticity/stretch-forming.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [strain composition diagram](/testing_characterisation/strain-composition-diagram.md)
- [plane strain tension test](/testing_characterisation/plane-strain-tension-test.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 301, 302, 303
[^R0443]: Formability and Damage in Electromagnetically Formed AA5754 and AA6111 (2004), p. 2
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 315, 323, 327
[^R0579]: Chapter 8: sheetmetal formability tests - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 17
