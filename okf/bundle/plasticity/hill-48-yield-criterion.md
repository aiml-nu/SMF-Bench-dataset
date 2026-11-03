---
type: Model
title: hill 48 yield criterion
description: Hill 48 is a quadratic anisotropic yield criterion extending von Mises, using Lankford r-values to describe sheet anisotropy.
tags:
- hill48
- yield criterion
- anisotropy
- lankford coefficient
- sheet metal
- plasticity
aliases:
- Hill 48 yield criterion
sources:
- id: R0090
  resource: /references/R0090.md
  title: Compensation of Springback Deformation in Sheet Metal Forming Analysis
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
- id: R0323
  resource: /references/R0323.md
  title: Comparison between incremental deformation theory and flow rule to simulate sheet-metal forming processes
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
- id: R0446
  resource: /references/R0446.md
  title: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hill 48 is a quadratic orthotropic yield criterion that extends von Mises to anisotropic sheet metal. It describes the full three-dimensional stress state and uses Lankford (R-value) coefficients measured at 0, 45 and 90 degrees to the rolling direction to define its parameters[^R0302][^R0090]. It is the simplest anisotropic plasticity model used in GTN-type analyses[^R0407].

# Key facts

### Formulation and parameters
- The yield function is f = sigma_eq - sigma, the equivalent stress minus the flow stress[^R0323].
- The equivalent stress has six non-zero components in the sheet frame (rolling, transverse and normal directions)[^R0407].
- The anisotropy matrix is built from Lankford coefficients r0, r45 and r90[^R0323][^R0090].
- Determining the material parameters requires three mechanical experiments[^R0302].
- For plane stress, the parameters follow from R0, R45 and R90; for DC06 these are 1.85, 2.06 and 2.51[^R0302].

### Limitations
- Quadratic criteria like Hill have difficulty capturing the flat regions of sheet yield surfaces[^R0407].

### Use in studies
- Hill 48 was used with an isotropic hardening curve for HC340LAD, although the software uses an isotropic-kinematic hardening hypothesis[^R0090].
- Both the incremental deformation and flow rule formulations in one work used Hill 48 to describe sheet anisotropy[^R0323].
- Hill 48 was used as the matrix criterion in early anisotropic GTN models[^R0407].
- Hill-48 (MAT-122) with anisotropy was used for the blank, with a constant friction coefficient of 0.175[^R0446].
- Hill-48 was used to transform experimental limiting strains into stress space, because stress and triaxiality cannot be measured directly during the LDH test[^R0446].

# Equations
- Average normal anisotropy: $r = 0.25(r_0 + 2r_{45} + r_{90})$, where $r_0$, $r_{45}$, $r_{90}$ are Lankford coefficients at 0, 45 and 90 degrees to rolling. Example: r0=0.77, r45=1.14, r90=1.07 gives r=1.03[^R0090].
- Plane stress parameters: $F=\frac{2R_0}{R_{90}(1+R_0)}$, $G=\frac{2}{1+R_0}$, $H=2-G$, $N=\frac{(2R_{45}+1)(R_{90}+R_0)}{R_{90}(1+R_{90})}$, where $R_0$, $R_{45}$, $R_{90}$ are R-values in the rolling, 45 degree and transverse directions[^R0302].
- Equivalent stress: $\sigma_{eq}=\left[H(\sigma_{11}-\sigma_{22})^2+G(\sigma_{11}-\sigma_{33})^2+F(\sigma_{22}-\sigma_{33})^2+2N\sigma_{12}^2+2M\sigma_{13}^2+2L\sigma_{23}^2\right]^{1/2}$, where H, F, G, L, M, N are anisotropy coefficients and $\sigma_{ij}$ are stress components in the sheet frame[^R0407].
- Equivalent stress from the anisotropy matrix: $\sigma_{eq}=\left(\langle\sigma\rangle [P] \{\sigma\}\right)^{1/2}$, where $[P]$ is built from $r_0$, $r_{45}$, $r_{90}$[^R0323].
- Effective stress from principal stresses (form as given in source, partially garbled): $\bar{\sigma} = \sqrt{\sigma_1^2 + \sigma_2^2 \cdot\frac{r_0(1+r_{90})}{r_{90}(1+r_0)} - \frac{2r_0}{1+r_0}\sigma_1\sigma_2}$, where $\sigma_1$, $\sigma_2$ are major and minor principal stresses and $r_0$, $r_{90}$ are r-values[^R0446].

# Related concepts

- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [material model](/process_design_simulation/material-model.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [yield surface](/plasticity/yield-surface.md)
- [r-value](/plasticity/r-value.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [flow rule theory](/plasticity/flow-rule-theory.md)
- [incremental deformation theory](/plasticity/incremental-deformation-theory.md)
- [anisotropy](/plasticity/anisotropy.md)
- [gurson tvergaard needleman model](/formability_failure/gurson-tvergaard-needleman-model.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [stress triaxiality](/formability_failure/stress-triaxiality.md)

[^R0090]: Compensation of Springback Deformation in Sheet Metal Forming Analysis (2012), p. 5, 6
[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 76, 81, 83
[^R0323]: Comparison between incremental deformation theory and flow rule to simulate sheet-metal forming processes (2012), p. 5, 6
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 138, 139, 147
[^R0446]: Microstructures, Forming Limit and Failure Analyses of Inconel 718 Sheets for Fabrication of Aerospace Components (2017), p. 11, 13
