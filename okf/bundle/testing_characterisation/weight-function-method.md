---
type: Operation
title: weight function method
description: A crack-compliance residual stress method that cuts an artificial crack, measures relieved strains, and inverts them through crack weight functions to recover the through-thickness residual stress normal to the cut.
tags:
- residual stress
- crack compliance
- weight function
- edm cutting
- strain gages
- stress intensity factor
sources:
- id: R0307
  resource: /references/R0307.md
  title: Measurement of Residual Stresses Using Fracture Mechanics Weight Functions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The weight function method is a residual stress measurement technique in which an artificial crack is created by a thin cut in a body containing residual stresses. Strain gages adjacent to the cut record the relieved strains as the cut depth increases incrementally. These strains are inverted through the crack weight functions of the cracked body to recover the residual stress normal to the cut through the thickness. [^R0307]

# Key facts
### Principle
- The cut relieves residual stresses normal to the crack face, and the relieved stresses deform the structure. [^R0307]
- The weight function is intrinsic to the crack geometry and independent of the stress, whereas the stress is the unknown. [^R0307]
- The stress intensity factor is inferred from measured displacement or strain rather than measured directly. [^R0307]

### Procedure
- The thin cut is commonly made by electric discharge machining (EDM). [^R0307]
- Strains are measured at incrementally increasing cut depths and related to the residual stresses through the weight functions. [^R0307]

### Implementation
- The crack-face stress intensity factor is computed from the virtual-force weight function. [^R0307]
- The residual stress is assumed to be a polynomial, strain compliances are computed, and a least squares system is solved for the polynomial coefficients. The stress distribution is then back-calculated. [^R0307]

# Equations
- Mode I stress intensity factor at crack depth $a$: $K_I(a)=\int_0^a m(x,a)\,\sigma(x)\,dx$, where $m(x,a)$ is the crack weight function, $\sigma(x)$ is the crack-face residual stress, and $x$ is the position through the depth. [^R0307]
- Residual stress expansion: $\sigma(x)=\sum_j A_j P_j(x)$, where $A_j$ are the unknown coefficients and $P_j(x)$ are orthogonal polynomials. [^R0307]

# Practical guidance
- Make the thin cut by electric discharge machining (EDM). [^R0307]
- Place strain gages adjacent to the cut and record strains at incrementally increasing cut depths. [^R0307]

# Related concepts

- [weight function](/formability_failure/weight-function.md)
- [stress intensity factor](/formability_failure/stress-intensity-factor.md)
- [residual stress](/springback_residual/residual-stress.md)
- [electric discharge machining](/tooling_equipment/electric-discharge-machining.md)
- [numerical integration of singularity](/process_design_simulation/numerical-integration-of-singularity.md)

[^R0307]: Measurement of Residual Stresses Using Fracture Mechanics Weight Functions (2000), p. 1, 2, 6, 10
