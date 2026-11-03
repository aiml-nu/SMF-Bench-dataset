---
type: Phenomenon
title: anticlastic curvature
description: Secondary curvature across the sheet width, orthogonal to the bending direction, arising from differential lateral contraction and expansion during bending; important for accurate springback prediction.
tags:
- sheet metal
- springback
- anticlastic curvature
- bending
- poisson effect
- plane strain
sources:
- id: R0068
  resource: /references/R0068.md
  title: Springback
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Anticlastic curvature is a secondary curvature that develops orthogonal to the bending direction, across the sheet width. It results from Poisson contraction and expansion during bending, since outer fibers contract laterally while inner fibers expand [^R0068]. Capturing it is essential for accurate springback prediction [^R0068].

# Key facts

### Origin and mechanism
- Anticlastic curvature develops orthogonal to bending because of differential lateral contraction at the inner and outer surfaces [^R0068].
- Bending about the principal axis produces a secondary curvature across the width, because outer fibers contract laterally and inner fibers expand [^R0068].

### Geometry dependence
- For narrow strips the anticlastic curvature is unimpeded and the cross section becomes circular with radius R/nu [^R0068].
- For wide sheets plane strain applies [^R0068].
- Searle's parameter beta = w^2/(Rt) indicates the regime: small beta approaches plane stress and large beta approaches plane strain [^R0068].

### Effect on springback and unloading
- Pure elastic bending and unloading produces zero springback with or without anticlastic effects [^R0068].
- Persistent anticlastic shape matters in bending and unbending, and it influences the moment and unloading response [^R0068].
- Poor treatment of anticlastic curvature is the principal source of error in draw-bend springback predictions with back forces near yield [^R0068].

# Equations
- $\beta=\frac{w^2}{Rt}$, Searle's parameter, where $w$ is sheet width, $R$ is bend radius and $t$ is thickness [^R0068].
- Narrow-strip cross section radius of curvature: $R/\nu$, where $R$ is bend radius and $\nu$ is Poisson's ratio [^R0068].

# Practical guidance
- Use 3-D shell or quadratic solid elements, which capture anticlastic curvature, when predicting draw-bend springback with back forces near yield [^R0068].

# Related concepts

- [springback](/springback_residual/springback.md)
- [shell element](/process_design_simulation/shell-element.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [bend ratio](/springback_residual/bend-radius-to-thickness-ratio.md)

[^R0068]: Springback (2006), p. 6, 16
