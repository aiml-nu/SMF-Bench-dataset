---
type: Phenomenon
title: eigenstrain
description: Eigenstrain is the inelastic strain field in a body whose elastic accommodation produces the residual stress field.
tags:
- eigenstrain
- residual stress
- thermomechanical forming
- inverse problem
- welding distortion
- sheet metal
sources:
- id: R0273
  resource: /references/R0273.md
  title: 'Form-Free Metal Shaping Using Additive Sheet Forming (ASF): Experimental Curvature Analysis and Surrogate Models for Thin Steel Sheets'
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Eigenstrain is the inelastic strain distribution within a body that gives rise to its residual stress field. Knowing the eigenstrain distribution fully characterises the residual stress and allows its evolution to be predicted. In thermomechanical forming it appears as permanent strain from local heating and cooling, producing shrinkage and bending [^R0273][^R0311].

# Key facts
- Permanent strain from local heating and cooling causes shrinkage and bending in thermomechanical forming [^R0273].
- In thin sheets (t below about 3 mm) low bending stiffness means a large fraction of welding-induced eigenstrain appears as visible deformation rather than residual stress [^R0273].
- The eigenstrain distribution is the inelastic strain field that gives rise to the residual stress field; knowing it fully characterises the residual stress and allows its evolution to be predicted [^R0311].
- Calculating residual stress from a known eigenstrain is the forward problem; inferring eigenstrain from incomplete measured strains or stresses is the harder inverse problem [^R0311].

# Equations
- Residual stress from eigenstrain: $\sigma_{ij}(x) = -C_{ijkl}\int_{-\infty}^{\infty} C_{pqmn}\varepsilon^*_{mn}(x')G_{kp,ql}(x-x')\,dx' + \varepsilon^*_{kl}(x)$, where $\sigma_{ij}$ is residual stress, $C$ are elastic stiffness coefficients, $\varepsilon^*$ is the eigenstrain, $G$ is the Green's function for displacement in an infinite body, and $x$, $x'$ are field and source positions [^R0311].

# Practical guidance
- Excessive line energy promotes buckling and burn-through, while insufficient heat input causes lack-of-fusion and poor bead geometry [^R0273].

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)
- [thermal distortion](/springback_residual/thermal-distortion.md)
- [additive sheet forming](/tooling_equipment/additive-sheet-forming.md)

[^R0273]: Form-Free Metal Shaping Using Additive Sheet Forming (ASF): Experimental Curvature Analysis and Surrogate Models for Thin Steel Sheets (), p. 4
[^R0311]: Residual stress and its role in failure (2007), p. 5
