---
type: Model
title: bifurcation theory
description: Stability-based method that finds the critical onset of necking, localization or wrinkling by detecting where the tangent stiffness loses positive definiteness and a secondary equilibrium path branches off.
tags:
- bifurcation
- wrinkling
- necking
- stability
- tangent stiffness
- plastic anisotropy
sources:
- id: R0337
  resource: /references/R0337.md
  title: 'Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams'
- id: R0382
  resource: /references/R0382.md
  title: Finite Element Analysis of the Wrinkling Behavior in the Elliptical Cup Deep Drawing Process
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
- id: R0389
  resource: /references/R0389.md
  title: Analysis of Wrinkling in Deep Drawing Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Bifurcation theory is a stability-based instability approach in which the tangent stiffness matrix becomes singular at a bifurcation point, so the solution can switch from the primary to a secondary equilibrium path. It predicts diffuse and localized necking from the constitutive response without assuming defects, and it is used to find the onset of wrinkling in thin shells under biaxial stress [^R0382][^R0337][^R0389][^R0385].

# Key facts

### Singularity and stability loss
- At a bifurcation point the linearized finite element stiffness matrix becomes singular and Newton-Raphson iteration cannot proceed along the primary path [^R0382].
- Stability is lost where the tangent stiffness ceases to be positive definite, i.e. where det[K]=0; because the determinant is hard to hit exactly in sheet forming, the bifurcation point is located by checking diagonal terms of the triangularized stiffness matrix [^R0382].

### Post-bifurcation analysis
- Post-bifurcation analysis uses the Riks continuation method along a secondary path, with an initial guess given by a scalar multiple of the eigenvector; the scalar is chosen to minimize deformation energy so the result does not depend on its arbitrary size [^R0382].

### Modeling requirements
- Bifurcation analysis of wrinkling requires elastic-plastic material modeling rather than rigid-plastic modeling because geometric stiffness is important [^R0382].
- Bifurcation theory is based on sound theoretical foundations but is applicable only to rate-independent materials [^R0337].
- For strain localization, bifurcation theory requires softening, which can be introduced by coupling with damage, by vertex effects from deformation theory, or by crystal plasticity [^R0337].
- Within the bifurcation analysis a theoretical hierarchy exists between the limit strains predicted by each bifurcation criterion [^R0337].

### Wrinkling predictions
- Bifurcation analysis of thin shallow shells under biaxial plane stress was used to find the onset of wrinkling in anisotropic sheets [^R0389].
- Deformation theory of plasticity gave more wrinkles and better agreement with experiments than Senior's one-dimensional theory, because simply replacing Young's modulus with the reduced modulus does not capture plasticity in buckling [^R0389].
- Critical drawing stress increases with drawing ratio, plastic anisotropy and work hardening index; plastic anisotropy has little effect on wrinkle wave number [^R0389].
- Bifurcation theory has been reported to predict the occurrence of wrinkling with reliable results [^R0385].

# Equations
- $Kv = 0$: eigenvalue problem defining the buckling mode $v$ at the singular point of the tangent stiffness matrix $K$ [^R0382].
- $\det[K]=0$: stability limit condition, the tangent stiffness matrix $K$ is singular at the bifurcation point [^R0382].
- $\Delta u^s = a\, v$: secondary-path displacement increment along the eigenvector $v$, where $a$ is a scalar chosen to minimize total deformation energy [^R0382].

# Practical guidance
- Plastic bifurcation theory is complex, so finite element simulation is often preferred for its simplicity and reliability [^R0385].

# Related concepts

- [wrinkling](/quality_defects/wrinkling.md)
- [plastic instability](/formability_failure/plastic-instability.md)
- [damage mechanics](/formability_failure/damage-mechanics.md)
- [Marciniak-Kuczynski model](/formability_failure/marciniak-kuczynski-model.md)
- [strain localization](/formability_failure/strain-localization.md)
- [continuation method](/process_design_simulation/continuation-method.md)
- [stiffness matrix](/process_design_simulation/stiffness-matrix.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [flange wrinkling](/quality_defects/flange-wrinkling.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [energy method for wrinkling](/formability_failure/energy-method-for-wrinkling.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)

[^R0337]: Investigation and comparative analysis of plastic instability criteria: Application to forming limit diagrams (2014), p. 16
[^R0382]: Finite Element Analysis of the Wrinkling Behavior in the Elliptical Cup Deep Drawing Process (2000), p. 2, 6, 7, 8
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 1
[^R0389]: Analysis of Wrinkling in Deep Drawing Processes (2019), p. 8, 9
