---
type: Phenomenon
title: boundary lubrication regime
description: Lubrication regime in which load is carried by asperity contact alone and friction is controlled by the shear strength of boundary films.
tags:
- boundary lubrication
- friction
- asperity contact
- sheet metal forming
- boundary films
- indentation pressure
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
In the boundary lubrication regime, load is carried purely by asperity contact, and friction is governed by the shear strength of adsorbed or reacted boundary films. Boundary lubricants such as fatty acids and organic sulfur, phosphorus and chlorine compounds form thin, tightly adherent films on the metal that reduce junction adhesion [^R0455]. For production sheet metal forming, pure boundary lubrication usually gives intolerable friction and wear [^R0455].

# Key facts

### Clean surfaces and light loads
- For clean surfaces, adhesion at contacting peaks gives a junction shear equal to the shear strength of the softer surface, with a friction coefficient of about 0.2 when contact fraction is proportional to pressure [^R0455].
- The indentation pressure of the softer surface is about five times its shear strength [^R0455].

### Boundary films and high pressure
- When mean pressure exceeds the indentation pressure of the softer surface, contact fraction approaches unity, the friction stress approaches the boundary film shear strength, and the friction coefficient falls with pressure [^R0455].

### Practical relevance
- Pure boundary lubrication usually gives intolerable friction and wear for production sheet metal forming [^R0455].
- Boundary lubrication matters during start-up and when debris causes unavoidable contact [^R0455].

# Equations
- $\mu = \tau_b / p_i$, where $\mu$ is the coefficient of friction in the boundary regime, $\tau_b$ is the boundary film shear strength, and $p_i$ is the indentation pressure of the softer surface [^R0455].
- $\alpha = p / p_i$, where $\alpha$ is the fraction of real contact area for light loads with plastic asperity contact, $p$ is the mean interface pressure, and $p_i$ is the indentation pressure [^R0455].

# Practical guidance
- Boundary lubrication is generally not adequate alone for production sheet metal forming, but it governs friction during start-up and when debris causes unavoidable contact [^R0455].

# Related concepts

- [mixed lubrication regime](/tribology/mixed-lubrication-regime.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [indentation pressure](/testing_characterisation/indentation-pressure.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 171, 172
