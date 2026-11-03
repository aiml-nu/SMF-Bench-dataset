---
type: Property
title: strain hardening index
description: The strain hardening index n is the exponent in the power-law flow curve sigma = K epsilon^n, governing how strongly sheet metal hardens and how it thins, stretches and springs back.
tags:
- strain hardening
- n-value
- power law
- flow curve
- sheet metal
- forming
aliases:
- strain hardening law
- strain-hardening index
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
- id: R0318
  resource: /references/R0318.md
  title: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test
- id: R0399
  resource: /references/R0399.md
  title: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation
- id: R0423
  resource: /references/R0423.md
  title: Tensile deformation behavior of aluminum alloys at warm forming temperatures
- id: R0556
  resource: /references/R0556.md
  title: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
- id: R0576
  resource: /references/R0576.md
  title: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The strain hardening index n is the exponent in the power-law flow relation sigma = K epsilon^n that describes how flow stress rises with true plastic strain. It is estimated from the slope of log stress against log strain on the tensile curve. It controls thinning, dome geometry, uniform elongation and springback in forming operations.[^R0556][^R0576][^R0151]

# Key facts

### Forming behaviour
- Materials with a larger strain hardening index have a more uniform thickness distribution and, at the same dome height, a larger thickness at the dome apex.[^R0318]
- A larger n-value produces less thinning at the top of the dome; the dome-top radius is smaller for smaller n because deformation localises at the dome centre.[^R0318]
- Among the material variables studied, only n significantly influences dome height and apex thickness and the dome height-radius relation.[^R0318]
- Higher n makes the material behave closer to elastic-ideally plastic, while lower n gives more elastic recovery.[^R0399]
- Increasing n reduces the springback ratio, so higher-hardening materials spring back less in this model.[^R0399]

### Dependence on temperature, strain rate and alloy
- For a fixed strain rate, n decreases with increasing temperature; for a fixed temperature, n increases with increasing strain rate.[^R0423]
- Precipitation hardened Al 6111-T4 keeps a higher strain hardening capability than the 5xxx alloys.[^R0423]
- The n value of Al 5182/Mn exceeds that of Al 5754, attributed to higher solute drag from its higher Mg content and extra Mn dispersoid strengthening.[^R0423]

### Fit and typical values
- The power law fits annealed low carbon steel sheet well except in the elastic regime and the first few percent of plastic strain.[^R0556]
- In a worked example, n was about 0.25 from fitting points at the true strain at point A and at maximum load, with K about 536 MPa; the maximum uniform strain of 0.24 was close to n.[^R0556]
- A steel tensile test gave a strength coefficient near 530 MPa and n of 0.24.[^R0576]
- Extrapolating the power law beyond the tensile strain range may or may not be valid depending on the material.[^R0556]
- Example material: sigma = 520 epsilon^0.18 MPa; sheet tension per unit width at strain 0.035 with 1 mm thickness is about 284 kN/m.[^R0151]
- The two worked examples give n values of about 0.25 and 0.24, and the example material in the other source uses 0.18; these are different materials and are not in conflict.[^R0556][^R0576][^R0151]

# Equations
- Power-law hardening: $\sigma = K\varepsilon^{n}$, where $\sigma$ is flow stress, $K$ the strength coefficient, $\varepsilon$ the true strain and $n$ the strain hardening index.[^R0556]
- Power law with rate dependence: $\sigma = K\varepsilon^{n}\dot{\varepsilon}^{m}$, where $\dot{\varepsilon}$ is strain rate and $m$ the strain rate sensitivity index.[^R0423]
- Strain hardening index from two points: $n=\frac{\ln\sigma_A-\ln\sigma_B}{\ln\varepsilon_A-\ln\varepsilon_B}$, where $\sigma_A,\sigma_B$ are flow stresses and $\varepsilon_A,\varepsilon_B$ true strains at two points on the flow curve.[^R0576]
- Equivalent form using maximum load point: $n=\frac{\log\sigma_{max.}-\log\sigma_A}{\log\varepsilon_u-\log\varepsilon_A}$, where $\varepsilon_u$ is the uniform strain at maximum load.[^R0556]
- Example flow stress: $\sigma=520\,\varepsilon^{0.18}$ MPa.[^R0151]

# Practical guidance
- Use a higher n to reduce thinning at the dome apex and springback in forming.[^R0318][^R0399]
- Account for the temperature and strain rate dependence of n: warmer forming lowers n, and faster strain rates raise it.[^R0423]
- Do not extrapolate the power law beyond the tested strain range without checking material validity.[^R0556]

# Related concepts

- [strength coefficient](/hardening_microstructure/strength-coefficient.md)
- [stretch forming](/plasticity/stretch-forming.md)
- [capstan equation](/tribology/capstan-equation.md)
- [flow stress](/plasticity/flow-stress.md)
- [dome thickness](/formability_failure/dome-thickness.md)
- [dome radius](/formability_failure/dome-radius.md)
- [viscous pressure bulge test](/testing_characterisation/viscous-pressure-bulge-test.md)
- [modified ludwik stress-strain relation](/hardening_microstructure/modified-ludwik-stress-strain-relation.md)
- [springback ratio](/springback_residual/springback-ratio.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [uniform elongation](/formability_failure/uniform-elongation.md)
- [solute drag](/hardening_microstructure/solute-drag.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 67, 68
[^R0318]: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test (2004), p. 3, 4, 7
[^R0399]: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation (2013), p. 9, 10
[^R0423]: Tensile deformation behavior of aluminum alloys at warm forming temperatures (2003), p. 5
[^R0556]: 1 Material properties - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 7, 8
[^R0576]: Solutions to exercises - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 1, 2
