---
type: Test Method
title: plane strain compression
description: Compression with zero strain in one direction, used to simulate rolling and measure flow stress of thin material.
tags:
- plane strain
- compression
- flow stress
- rolling
- friction
- sheet metal
aliases:
- plain strain compression
- plane-strain compression
sources:
- id: R0116
  resource: /references/R0116.md
  title: Plane-strain compression of aluminum crystals
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Plane strain compression is a compression test in which strain in one direction is zero, achieved by constraining lateral spreading with wide dies and a rigid surrounding material. It is often claimed to resemble rolling and is used to test thin material. The test has been applied to aluminum single crystals and to sheet metals under ideal conditions.

# Key facts

### Specimen and test geometry
- The test can test thin material down to about 0.5 to 1 mm thickness. [^R0317]
- A thickness-to-width ratio between 1/4 and 1/2 is recommended for rather homogeneous deformation with moderate friction influence. [^R0317]
- Specimen breadth should be larger than the die width, and specimen length should be much larger than the die width, so that rigid material restrains lateral spread. [^R0317]
- Lateral spreading was constrained by unloading regions adjacent to the plastic zone, so the width strain is approximately zero. [^R0116]

### Stress and friction behaviour
- In frictionless plane strain compression with wide dies, the whole workpiece in the gap becomes plastic and material escapes by lateral flow. [^R0317]
- Friction raises die pressure above the frictionless prediction. [^R0317]
- Average contact pressure equals flow stress in plane strain. [^R0317]
- Effective stress equals 0.866 times the plane strain flow stress, and effective strain equals 1.155 times the thickness strain. [^R0317]
- Friction from a Teflon film elevated measured stress by roughly 200-300 psi for a crystal with orientation factor M = 2.5, which must be corrected when comparing with tension data. [^R0116]
- Friction is determined by comparing grid pattern deformation with FEA, and a dead zone and shear band form near the die edges. 

### Observed lateral spreading and predictions
- Average lateral spreading was about 20% of the compressive strain for the (110)[110] crystal, and below 10% of the compressive strain in all other crystals. [^R0116]
- Stress under a given strain state was obtained from the yield locus by applying the normality rule to the strain vector. [^R0456]
- Calculated plane strain compression curves for prestrained steel agreed satisfactorily with experiment. [^R0456]

# Equations
- True compressive stress: $\sigma = P/(w\,t)$, where $P$ is the indentation load, $w$ is the crystal width, and $t$ is the indentor width. [^R0116]
- True compressive strain: $\epsilon = \ln(h_0/h)$, where $h_0$ is the initial thickness and $h$ the current thickness. [^R0116]
- Contact pressure and effective quantities: $p=\sigma_y=\frac{F}{wb}$, $\bar\sigma=\frac{\sqrt{3}}{2}\sigma_y$, $\bar\varepsilon=\frac{2}{\sqrt{3}}\varepsilon_y$, $\varepsilon_y=\ln\frac{t_0}{t}$, where $p$ is contact pressure, $F$ the force, $w$ the specimen width, $b$ the die thickness, $\sigma_y$ and $\varepsilon_y$ the plane strain components, and $t_0$ and $t$ the initial and current thickness. [^R0317]

# Practical guidance
- Use the thickness-to-width ratio between 1/4 and 1/2 for rather homogeneous deformation with moderate friction influence. [^R0317]
- Make specimen breadth larger than the die width and length much larger than the die width so rigid material restrains lateral spread. [^R0317][^R0116]
- Correct measured stress for friction-induced elevation before comparing with tension data. [^R0116]

# Related concepts

- [friction](/tribology/friction.md)
- [flow curve](/hardening_microstructure/flow-curve.md)
- [bishop and hill analysis](/plasticity/bishop-and-hill-analysis.md)
- [texture hardening](/hardening_microstructure/texture-hardening.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [plastic zone proportion parameter](/process_design_simulation/plastic-zone-proportion-parameter.md)
- [flow rule](/plasticity/levy-mises-flow-rule.md)
- [dead zone](/process_design_simulation/dead-zone.md)
- [slab method](/process_design_simulation/slab-method.md)
- [yield surface](/plasticity/yield-surface.md)
- [prestrain](/hardening_microstructure/prestrain.md)

[^R0116]: Plane-strain compression of aluminum crystals (1966), p. 2, 4, 6
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 94, 121, 122, 123, 124, 466, 469, 471
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 114
