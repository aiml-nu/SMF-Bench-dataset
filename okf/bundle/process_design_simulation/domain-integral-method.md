---
type: Operation
title: domain integral method
description: A finite element technique that converts the J-integral into an area or volume integral over a ring of elements around the crack front, equivalent to virtual crack extension.
tags:
- fracture mechanics
- j-integral
- finite element
- virtual crack extension
- domain integral
- elastic-plastic
sources:
- id: R0276
  resource: /references/R0276.md
  title: On the Path-Dependence of the J-Integral Near a Stationary Crack in an Elastic-Plastic Material
- id: R0280
  resource: /references/R0280.md
  title: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The domain integral method is a finite element technique that converts the J contour integral into an area (or, in 3-D, volume) integral over a ring of elements around the crack front. It is equivalent to the virtual crack extension method. For a circular annulus with a suitable weighting function, it yields the radial average of J between the inner and outer radii.[^R0280][^R0276]

# Key facts

### Numerical advantages
- The method is preferred over contour integrals in finite element codes because it avoids extrapolating discontinuous Gauss-point stresses to nodes.[^R0280]
- It gives accurate J values even with quite coarse meshes, because the integral averages over a domain of elements, reducing the effect of local errors.[^R0280]

### Origin and naming
- The method was first suggested by Parks and further developed by DeLorenzi; it is also known as the virtual crack extension method.[^R0280]

### Weighting function and averaging
- For a circular annulus with a weighting function that is unity on the inner boundary and zero on the outer boundary, the domain integral equals the radial average of J between the inner and outer radii.[^R0276]

### Validity
- The domain integral formulation was derived for nonlinear elastic materials and is strictly valid only where J is path-independent.[^R0276]
- The notes state that it still gives a valid radial average for elastic-plastic flow theory.[^R0276]

### 3-D application
- In 3-D, a local J is obtained by applying the virtual crack extension to a single node on the crack front; a shift of the crack front node gives a crack area increase linear in the shift magnitude.[^R0280]

# Equations
- Domain integral with weighting function $q$: $J_{\text{avg}}$ equals the radial average of $J$ between inner radius $r_1$ and outer radius $r_2$, where $q=1$ at $r_1$ and $q=0$ at $r_2$. Symbols: $J$ = J-integral, $q$ = weighting function, $r_1, r_2$ = inner and outer radii of the annulus.[^R0276]
- Crack area increase under a crack front node shift $\delta$: $\Delta A \propto \delta$ (linear in shift magnitude $\delta$).[^R0280]

# Practical guidance
- Prefer the domain integral over contour integrals in finite element codes to avoid extrapolating discontinuous Gauss-point stresses to nodes.[^R0280]
- Coarse meshes can be used with the domain integral, since it averages over a domain of elements.[^R0280]

# Related concepts

- [J-integral](/formability_failure/j-integral.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [path-dependence of the J-integral](/formability_failure/path-dependence-of-the-j-integral.md)
- [virtual crack extension](/process_design_simulation/virtual-crack-extension.md)
- [contour dependence](/process_design_simulation/contour-dependence.md)

[^R0276]: On the Path-Dependence of the J-Integral Near a Stationary Crack in an Elastic-Plastic Material (2011), p. 2
[^R0280]: Numerical Aspects of the Path-Dependence of the J-Integral in Incremental Plasticity (2001), p. 7, 8
