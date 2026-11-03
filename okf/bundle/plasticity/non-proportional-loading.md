---
type: Phenomenon
title: non proportional loading
description: Loading in which the stress or strain ratio, or stress direction, changes during deformation so that the response depends on loading history and the yield surface shape and normal govern plastic flow.
tags:
- plasticity
- multiaxial loading
- ratcheting
- yield surface
- loading path
- history dependence
aliases:
- non-proportional loading
sources:
- id: R0049
  resource: /references/R0049.md
  title: Some applications of Burzynski yield condition in metal plasticity
- id: R0097
  resource: /references/R0097.md
  title: A plasticity model with yield surface distortion for non proportional loading
- id: R0290
  resource: /references/R0290.md
  title: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material
- id: R0301
  resource: /references/R0301.md
  title: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Non proportional loading is multiaxial loading in which the stress components do not vary in fixed proportion, so the stress direction or ratio changes during plastic deformation. The deviatoric stress tensors are then not collinear, and the yield surface shape and normal affect plastic flow. The material response depends on the loading history, which makes ratcheting harder to predict [^R0097][^R0301].

# Key facts

### Definition and flow behaviour
- Loading in which the strain or stress ratio changes during deformation; the material response depends on the loading history [^R0097].
- In non proportional loading the stress path can reach any point of the yield surface, so the shape of the surface determines the plastic flow direction through normality [^R0097].
- In two-dimensional ratchetting the normal of the yield surface is not collinear with S-X when loading is non proportional, changing the predicted behaviour [^R0097].

### Ratcheting and strain accumulation
- Ratcheting becomes much harder to predict when cyclic loading is multiaxial and non-proportional, as the stress components vary with different timing [^R0301].
- Effects of non-proportional stress paths on strain accumulation in austenitic stainless steels have been studied for a long time [^R0301].

### Test paths
- Tension followed by torsion and compression followed by torsion paths contain corners that provide a rigorous test of a plasticity model [^R0049].
- Thin-walled tubes of Inconel 718 with outer diameter 21.0 mm, inner diameter 15.9 mm and gauge length 25 mm were tested in axial-torsional loading [^R0049].

### Discontinuous versus continuous loading (DX54)
- Discontinuous loading (with unloading) in DX54 gave about 19 % higher maximum force and 37 % higher total displacement than continuous loading [^R0290].
- Final strain ratio in DX54 was 0.97 under discontinuous loading and 0.78 under continuous loading [^R0290].

# Equations
- Axial stress in tube tests: $\sigma_{11}=\frac{4P}{\pi(D_0^2-D_i^2)}$, where $P$ is axial load, $D_0$ outer diameter, $D_i$ inner diameter [^R0049].
- Shear stress in torsion: $\sigma_{12}=\frac{16TD_0}{\pi(D_0^4-D_i^4)}$, where $T$ is torque, $D_0$ outer diameter, $D_i$ inner diameter [^R0049].

# Practical guidance
- Use tension followed by torsion and compression followed by torsion paths as a rigorous test of a plasticity model [^R0049].

# Related concepts

- [strength differential effect](/plasticity/strength-differential-effect.md)
- [huber mises yield criterion](/plasticity/huber-mises-yield-criterion.md)
- [yield surface distortion](/plasticity/yield-surface-distortion.md)
- [ratchetting](/plasticity/ratchetting.md)
- [strain path change](/hardening_microstructure/strain-path-change.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [stress path](/hardening_microstructure/stress-path.md)
- [strain ratcheting](/hardening_microstructure/strain-ratcheting.md)

[^R0049]: Some applications of Burzynski yield condition in metal plasticity (2011), p. 2, 5
[^R0097]: A plasticity model with yield surface distortion for non proportional loading (2001), p. 1, 8
[^R0290]: Effect of continuous and discontinuous non-proportional loadings on formability of DX54 sheet material (2024), p. 13, 14
[^R0301]: Modeling of the Stress Path-Dependent Strain Ratcheting Behaviour of 304L Stainless Steel Through Crystal Plasticity Frameworks (2025), p. 2
