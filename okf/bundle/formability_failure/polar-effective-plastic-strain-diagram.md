---
type: Model
title: polar effective plastic strain diagram
description: A proposed forming limit diagram that plots effective plastic strain as radius and strain-rate direction as polar angle.
tags:
- forming limit
- polar diagram
- effective plastic strain
- strain path
- FLD
- constitutive law
sources:
- id: R0303
  resource: /references/R0303.md
  title: Path independent forming limits in strain and stress spaces
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The polar effective plastic strain (PEPS) diagram is a proposed forming limit diagram in which the effective plastic strain is the radius and the direction of the principal plastic strain-rate ratio is the polar angle. It is described as path-independent and similar in shape to the conventional strain FLD. Its limit representation depends on the constitutive law used to compute the effective plastic strain.

# Key facts

### Correspondence and path behaviour
- The PEPS diagram has a one-to-one mathematical correspondence with the stress-based FLC, and its forming limit curve is insensitive to strain path changes in experiments. [^R0303]
- The PEPS FLC has a low point (cusp) at plane strain, similar to the as-received strain FLC. [^R0303]

### Orientation and intuition
- In the PEPS diagram the radial directions for uniaxial, plane-strain and equal-biaxial states are parallel to the corresponding directions in the conventional strain FLD, which makes it intuitive for engineers. [^R0303]

### Limitations and misuse
- The effective plastic strain depends on the constitutive law, whereas the diagram itself does not depend on the stress-strain relation. These two statements are both reported as the source's position on the limitation. [^R0303]
- Plotting net strain tensor components or EPS values without considering strain path in the PEPS diagram is a misuse. [^R0303]

# Equations
- $\theta=\tan^{-1}(\dot{\varepsilon}_2/\dot{\varepsilon}_1)$, where $\theta$ is the polar angle and $\dot{\varepsilon}_1$, $\dot{\varepsilon}_2$ are the current principal plastic strain rates. [^R0303]
- $(y,x)=(\bar{\varepsilon}_p\cos\theta,\ \bar{\varepsilon}_p\sin\theta)$, where $\bar{\varepsilon}_p$ is the effective plastic strain, $\theta$ the polar angle, and $x$, $y$ are Cartesian plotting coordinates with no physical meaning, used only to plot a polar diagram with standard software. [^R0303]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [effective plastic strain](/hardening_microstructure/effective-plastic-strain.md)
- [stress-based forming limit curve](/formability_failure/stress-based-forming-limit-curve.md)
- [strain path](/formability_failure/strain-path.md)

[^R0303]: Path independent forming limits in strain and stress spaces (2012), p. 3, 9, 11
