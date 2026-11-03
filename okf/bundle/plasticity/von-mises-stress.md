---
type: Model
title: von mises stress
description: Von Mises stress is a scalar equivalent stress that depends only on principal stress differences and is used as a yield criterion and distortion measure for isotropic metals.
tags:
- von mises stress
- equivalent stress
- yield criterion
- deviatoric stress
- stress measure
- sheet metal
aliases:
- von Mises stress
sources:
- id: R0066
  resource: /references/R0066.md
  title: Equivalent Stress (Solid Mechanics I - Understanding the Physics)
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
- id: R0147
  resource: /references/R0147.md
  title: Topology Optimization of a Stamping Die
- id: R0308
  resource: /references/R0308.md
  title: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Von Mises stress is a scalar equivalent stress derived from the stress deviator and widely used as a measure of material distortion. It depends only on differences between principal stresses and not on hydrostatic pressure. It is used as the yield criterion and as a single-number residual stress measure for isotropic metals[^R0066][^R0077][^R0100].

# Key facts

### Definition and calculation
- Von Mises stress can be calculated either from the stress components or from the principal stresses, and both give the same value for a given stress state[^R0066].
- In the principal coordinate system it is expressed through the differences between the three principal stresses and plotted as a cylinder whose octahedral cross-section is a perfect circle[^R0066].

### Geometry and invariance
- All stress states on the same von Mises cylinder have the same von Mises stress, even though their individual principal stresses differ[^R0066].
- The von Mises cylinder extends infinitely along the hydrostatic axis, so adding the same hydrostatic pressure to all principal stresses does not change the von Mises stress[^R0066].
- A larger von Mises stress corresponds to a cylinder of larger radius, and a smaller one to a smaller radius; zero von Mises stress collapses to the hydrostatic axis[^R0066].
- Because only principal stress differences matter, it is a good equivalent stress for representing material distortion[^R0066].

### Use in analysis
- In the solid mechanics interface, von Mises stress is provided as a standard output variable together with the Tresca stress and principal stress invariants[^R0077].
- The isotropic Huber-von Mises-Hencky yield locus is used as the reference for comparing measured initial yield surfaces of CP-Ti, Ti-Cu bimetal and SS316L[^R0100].
- In a residual stress study, the von Mises equivalent stress taken just after punch release was used as the remaining stress to compare with X-ray results[^R0308].
- The authors concluded that equivalent and principal stresses are reliable for residual stress determination in plastically deformed metalworking parts[^R0308].
- In a die study, the optimized die had maximum von Mises stress of 140 MPa, 32 % higher than the original 106 MPa; the increase was mostly from one locally exposed element suspected to be a discretisation error[^R0147].

# Equations
- $\sigma_{eq}=\sqrt{\frac{3}{2}S_{ij}S_{ij}}$, where $\sigma_{eq}$ is the equivalent von Mises stress and $S_{ij}$ are the components of the deviatoric stress tensor[^R0100].

# Practical guidance
- Compare die stress states using von Mises stress and check against yield; verify that peak values are not driven by a single locally exposed element, as in the die study where a suspected discretisation error contributed most of the 32 % increase[^R0147].

# Related concepts

- [equivalent stress](/plasticity/equivalent-stress.md)
- [hydrostatic stress](/plasticity/hydrostatic-stress.md)
- [principal stress](/plasticity/principal-stress.md)
- [yield](/economics_sustainability/yield.md)
- [stress linearization](/testing_characterisation/stress-linearization.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [yield surface](/plasticity/yield-surface.md)
- [yield stress](/plasticity/yield-stress.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [residual stress](/springback_residual/residual-stress.md)

[^R0066]: Equivalent Stress (Solid Mechanics I - Understanding the Physics) (2019), p. 3, 4, 5, 6, 7, 9, 10
[^R0077]: Structural Mechanics Module User's Guide (2017), p. 586
[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 23, 24, 25, 28
[^R0147]: Topology Optimization of a Stamping Die (2006), p. 64, 67
[^R0308]: Analyses of Residual Stresses on Stamped Valves by X-Ray Diffraction and Finite Elements Method (2006), p. 4, 9
