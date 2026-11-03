---
type: Test Method
title: plane-strain tensile test
description: A tensile test using a wide specimen with a narrowed centre gauge section or notched specimen to impose zero minor strain and measure plane-strain limit strains.
tags:
- plane strain
- tensile test
- notched specimen
- forming limit curve
- limit strain
- sheet metal
aliases:
- plane strain tensile test
sources:
- id: R0293
  resource: /references/R0293.md
  title: Determination of Forming Limit Curves - Strain Path and Failure Analysis
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The plane strain tensile test uses specially shaped tensile specimens to produce a state of zero minor strain in the central gauge region. Standard uniaxial tension cannot reach this state because it gives only negative minor strain. Notched or width-constrained specimens are therefore used to measure the plane-strain point at the lowest point of the forming limit curve.

# Key facts

### Specimen geometry
- Plane-strain specimens are notched tensile specimens with a notch radius of 3 mm and a parallel length of 1 mm. [^R0293]
- Plane-strain specimens are cut parallel to the rolling direction. [^R0293]
- A wide specimen with a narrowed centre gauge section forces zero minor strain for measuring plane-strain limit strains. [^R0412]

### Strain state
- Increasing specimen width and decreasing gauge length shifts the strain state toward plane strain, with the central gauge region deforming in plane strain. [^R0412]
- Uniaxial tension gives negative minor strain only, so plane-strain behaviour must be obtained from specialised specimens such as this one or the width-constrained method. [^R0412]

# Practical guidance
- Use notched or width-constrained tensile specimens when plane-strain limit strains are required, since uniaxial tension does not provide them. [^R0412]
- Cut plane-strain specimens parallel to the rolling direction. [^R0293]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [uniaxial tensile test](/testing_characterisation/uniaxial-tensile-test.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [rolling direction](/plasticity/rolling-direction.md)
- [plane strain](/plasticity/plane-strain.md)

[^R0293]: Determination of Forming Limit Curves - Strain Path and Failure Analysis (2022), p. 4
[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 155
