---
type: Equation
title: hookes law
description: Hooke's law is the linear elastic relation between stress and strain, including its isotropic, plane stress and plane strain forms and relations among elastic constants.
tags:
- elasticity
- hookes law
- stress-strain
- elastic constants
- plane stress
- plane strain
sources:
- id: R0128
  resource: /references/R0128.md
  title: 'Mechanical Performance: States of Stress (Unit 4)'
- id: R0129
  resource: /references/R0129.md
  title: What Is the Difference Between Plane Stress and Plane Strain?
- id: R0555
  resource: /references/R0555.md
  title: 'Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hooke's law is the linear relation between stress and elastic strain. It relates stress to strain through elastic constants, and for isotropic materials it reduces to a form with Lamé coefficients. It is specialised to plane stress and plane strain by removing or eliminating the out-of-plane components.

# Key facts

### Elastic constant relations
- Shear modulus G is related to Young's modulus E and Poisson's ratio nu by G = E / (2(1+nu)) [^R0128][^R0555].
- For isotropic linear elasticity, the bulk modulus is E/(3(1-2nu)) and the shear modulus is E/(2(1+nu)) [^R0555].

### Worked example
- A wire of 300 m stretched 2 cm gives a strain of about 6.6e-5; with a 5 mm diameter and 200 N load, a modulus near 154 GPa is obtained in the worked example [^R0128].

### Plane strain and plane stress
- For plane strain, Hooke's law is obtained by removing the three strain components that are zero from the full 3D formulation [^R0129].
- In COMSOL, plane stress is implemented by using full 3D Hooke's law with an extra unknown for the out-of-plane strain, avoiding special plane stress forms for each material model [^R0129].

# Equations
- Shear modulus: $G = \frac{E}{2(1+\nu)}$, where $E$ is Young's modulus, $\nu$ is Poisson's ratio and $G$ is the shear modulus [^R0128].
- Generic linear elastic relation: $\sigma = \mathbf{C}:\varepsilon$, with $\mathbf{C}$ built from $E$, $\nu$ and $G$, where $\sigma$ is stress and $\varepsilon$ is strain [^R0129].
- Isotropic Hooke's law: $\sigma=\lambda\theta I+2\mu\varepsilon$, where $\lambda$ and $\mu$ are Lamé coefficients, $\theta$ is dilatation and $\varepsilon$ is strain [^R0555].

# Related concepts

- [plane stress](/plasticity/plane-stress.md)
- [plane strain](/plasticity/plane-strain.md)
- [elastic strain energy](/economics_sustainability/elastic-strain-energy.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [elastoplasticity](/plasticity/elastoplasticity.md)

[^R0128]: Mechanical Performance: States of Stress (Unit 4) (), p. 27
[^R0129]: What Is the Difference Between Plane Stress and Plane Strain? (2021), p. 5, 6
[^R0555]: Chapter 1: mathematical background - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 8, 9
