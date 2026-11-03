---
type: Phenomenon
title: thin film lubrication
description: Lubrication regime in which the mean film thickness is comparable to surface roughness yet the lubricant film still carries most of the load, so roughness lay direction strongly affects film thickness and friction.
tags:
- lubrication
- thin film
- surface roughness
- reynolds equation
- friction
- sheet metal forming
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0470
  resource: /references/R0470.md
  title: 'Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The thin film regime is a lubrication regime in which the mean film thickness is of the same order as surface roughness, while contact between the surfaces remains relatively small and the lubricant film still carries most of the load [^R0455][^R0456]. In this regime the lubricant can be modelled as a continuum with roughness included, and the Reynolds equation loses applicability because roughness influences fluid flow [^R0455][^R0470]. The film thickness to roughness ratio lies between 3 and 10 [^R0470].

# Key facts

### Regime boundaries
- Mean film thickness is of the same order as surface roughness [^R0455][^R0456].
- Film thickness to roughness ratio is between 3 and 10 [^R0470].
- Contact between surfaces is relatively small [^R0455][^R0456].

### Effect of roughness lay
- Roughness lays parallel to the direction of motion, or multidirectional lays, give thinner mean films and higher friction than a smooth surface [^R0455][^R0456].
- Lays normal to the motion give thicker films and lower friction [^R0455][^R0456].

### Modelling and analysis
- In this regime the Reynolds equation is not valid, so the averaged Reynolds equation with flow factors is used [^R0470].
- Christensen's isoviscous thin film theory is the basis for thin film analyses [^R0456].
- No direct analyses of thin film metal forming processes had been published; thin film analyses for solid lubricants were still under development [^R0455].
- Notes disagree on the analytical status for metal forming: one source says no analytical method existed for metal forming in this regime [^R0456], while the other says no direct analyses had been published [^R0455].

# Equations
- $\frac{dp}{dx} = \frac{12\mu}{E(h^3)}\left[(U+V)\langle h\rangle + C_2\right]$, a Reynolds-type thin film relation for roughness lays along the motion [^R0455]. Here $p$ is pressure, $\mu$ is viscosity, $h$ is film thickness, $U$ and $V$ are surface velocities, $E$ is the expectancy operator over roughness, and $C_2$ is a constant.
- $\tau_f$ = mean value of local friction stress over roughness fluctuations, the thin film mean friction stress, which does not include friction from surface contact [^R0455].
- $\mu = \frac{\tau_f}{p}$, the coefficient of friction defined as friction stress divided by local interface pressure in a constant coefficient model [^R0456]. Here $\mu$ is the coefficient of friction, $\tau_f$ is friction stress and $p$ is local interface pressure.

# Practical guidance
- Roughness lays normal to the direction of motion are favourable, since they give thicker films and lower friction than lays parallel to motion or multidirectional lays [^R0455][^R0456].

# Related concepts

- [surface roughness](/quality_defects/surface-roughness.md)
- [mixed lubrication](/tribology/mixed-lubrication.md)
- [thick film lubrication](/tribology/thick-film-lubrication.md)
- [mixed lubrication regime](/tribology/mixed-lubrication-regime.md)
- [friction stress](/tribology/friction-stress.md)
- [lubrication regime](/tribology/lubrication-regime.md)
- [averaged reynolds equation](/tribology/averaged-reynolds-equation.md)
- [flow factor](/tribology/flow-factor.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 169, 170
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 169, 170, 171
[^R0470]: Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime (2015), p. 1, 2
