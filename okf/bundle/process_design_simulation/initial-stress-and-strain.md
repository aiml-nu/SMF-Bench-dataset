---
type: Property
title: initial stress and strain
description: Pre-existing stress or strain state added to the constitutive relation before any load or constraint is applied.
tags:
- constitutive relation
- initial stress
- initial strain
- prestress
- green-lagrange strain
- shell elements
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Initial stress and initial strain are prescribed pre-existing stress or strain states that enter the constitutive relation before loads or constraints are applied. They are contributions to the constitutive response rather than initial values in the mathematical sense. The initial strain is subtracted from the total strain before the constitutive law is applied, and the initial stress is added to the computed stress. [^R0077]

# Key facts

### Definition and treatment
- Initial stress and strain values are a contribution to the constitutive relation, not initial values in the mathematical sense. [^R0077]
- The given stress is always added to the stress tensor. [^R0077]
- The initial strain is subtracted from the total strain before the constitutive law is applied, while the initial stress is added to the computed stress. [^R0077]
- The effect of an initial strain is analogous to that of a thermal strain. [^R0077]

### Geometric nonlinearity
- In geometrically nonlinear analysis, initial stresses are interpreted as second Piola-Kirchhoff stresses and initial strains as Green-Lagrange strains. [^R0077]

### Shell input
- Initial stress is specified as initial in-plane force, initial moment and initial out-of-plane shear force, interpreted in the shell local system by default. [^R0077]
- Initial strain is specified as initial membrane strain, initial bending strain and initial transverse shear strain. [^R0077]
- Initial axial strain and initial axial stress are specified as inputs. [^R0077]

# Equations
- $\sigma = \sigma_0 + C : (\varepsilon - \varepsilon_0)$, linear elasticity with initial strain. Here $\sigma$ is the resulting stress, $\sigma_0$ the initial stress, $C$ the elasticity tensor, $\varepsilon$ the total strain and $\varepsilon_0$ the initial strain. [^R0077]

# Practical guidance
- Initial stresses and strains should be entered in the stated stress and strain measures when geometric nonlinearity is active, since second Piola-Kirchhoff and Green-Lagrange measures apply. [^R0077]

# Related concepts

- [external stress](/process_design_simulation/external-stress.md)
- [linear elastic material](/plasticity/linear-elastic-material.md)
- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)
- [hygroscopic swelling](/process_design_simulation/hygroscopic-swelling.md)
- [thermal strain](/rate_temperature/thermal-strain.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 227, 228, 477, 628, 629, 808, 809
