---
type: Defect
title: side-wall wrinkling
description: Wall wrinkling is buckling of the unsupported side wall of a deep-drawn cup, which is harder to suppress than flange wrinkling and is studied through FE simulation with different constitutive models.
tags:
- wrinkling
- deep drawing
- side wall
- constitutive model
- finite element
- numisheet 2014
aliases:
- wall wrinkling
sources:
- id: R0380
  resource: /references/R0380.md
  title: Wrinkling defect prediction and formability improvement in cylindrical deep drawing of Al-Li alloy using FEM
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Wall wrinkling is wave-like out-of-plane buckling of the cup side wall during deep drawing of cylindrical cups. The side wall is poorly supported by forming tools, so it develops more easily than flange wrinkling [^R0380][^R0385]. Its wrinkle number and amplitude are studied by finite element simulation with different constitutive models, compared against Numisheet 2014 Benchmark 4 experiments [^R0385].

# Key facts

### Support and suppression
- Side walls are comparatively unsupported by forming tools, so the blank holding force needed to prevent side-wall wrinkling is much higher than that needed for flange wrinkling [^R0385][^R0380].
- Wall wrinkling is hard to suppress for this reason [^R0385].

### Simulation and model dependence
- The study uses finite element analysis in ABAQUS to test the capability of different constitutive models to simulate side-wall wrinkling in cylindrical cup drawing [^R0385].
- Constitutive model choice affects the predicted side-wall wrinkling response, so different yield functions are compared for the same blank [^R0385].
- Predictions were verified against experimental data from the literature and from Numisheet 2014 Benchmark 4 [^R0385].

### Experimental results (Numisheet 2014 Benchmark 4)
- Side-wall wrinkling profiles were measured at two cross sections perpendicular to the cup axis, at 3.5 mm and 5.5 mm in the negative z direction, after 20 mm punch displacement [^R0385].
- Experiments showed 13 wrinkles at both measured cross sections [^R0385].
- The CPB06ex2 and Hill'48 based models predicted 14 wrinkles, while other constitutive models predicted 12 wrinkles [^R0385].
- Predicted wrinkle number from the constitutive models agreed satisfactorily with experiments [^R0385].
- Predicted wrinkle amplitude deviated considerably from experiments in the plane at z = -5.5 mm, so amplitude prediction is less reliable than wrinkle count [^R0385].
- The numerical amplitude was higher than the experimental one at 5.5 mm; this is attributed to using a constant friction coefficient, since friction may vary as the punch moves [^R0385].
- Von Mises with kinematic hardening was unsuccessful in predicting side-wall wrinkling when both cross sections were considered [^R0385].

# Equations
No equations are given in the source notes.

# Practical guidance
- Expect the blank holding force needed to suppress side-wall wrinkling to be much higher than that needed for flange wrinkling [^R0385].
- Treat predicted wrinkle count as more reliable than predicted amplitude when comparing constitutive models [^R0385].
- Consider that a constant friction coefficient may cause overpredicted amplitude, because friction may vary as the punch moves [^R0385].

# Related concepts

- [constitutive model](/plasticity/constitutive-model.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [flange wrinkling](/quality_defects/flange-wrinkling.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [punch force](/process_design_simulation/punch-force.md)
- [yield function](/plasticity/yield-function.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [hill 1948 yield criterion](/plasticity/hill-1948-yield-criterion.md)

[^R0380]: Wrinkling defect prediction and formability improvement in cylindrical deep drawing of Al-Li alloy using FEM (2019), p. 1
[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 1, 2, 4, 7, 11
