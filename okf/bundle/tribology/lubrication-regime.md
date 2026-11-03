---
type: Phenomenon
title: lubrication regime
description: Lubrication regimes in metal forming are classes of lubricant film state (thick film, thin film, mixed, boundary) set mainly by film thickness relative to surface roughness, and they govern friction.
tags:
- lubrication
- friction
- sheet metal forming
- film thickness
- boundary lubrication
- deep drawing
aliases:
- lubrication regimes
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Lubrication regime is the classification of the lubricant film state at the tool-workpiece interface into thick film, thin film, mixed and boundary regimes. The regime is determined mainly by lubricant film thickness relative to surface roughness, and it governs the friction level in metal forming and sheet metal forming. [^R0456][^R0455]

# Key facts

### Regimes and what controls friction
- Four main lubrication regimes occur in sheet metal forming with liquid or solid lubricants: thick film, thin film, mixed and boundary; friction characteristics differ in each and must be recognised when modelling. [^R0456]
- In hydrodynamic (thick film) lubrication a thick film separates the surfaces and friction depends only on lubricant viscosity, speed and pressure. [^R0456]
- In boundary lubrication, asperities contact and friction is controlled by adsorption and physio-chemical reactions rather than bulk viscosity. [^R0456]
- Hydrodynamic, mixed and boundary lubrication differ in how much the surfaces touch and which lubricant properties control friction. [^R0456]

### Film thickness criterion
- The most important factor deciding the lubrication regime is the thickness of the lubricant film separating the surfaces. [^R0455]
- The thick film regime applies when the mean film thickness is more than ten times the sum of the arithmetic average roughnesses of the two surfaces. [^R0456]
- In the thick film regime the mean film thickness is substantially larger than the surface roughnesses; quantitatively it may exceed ten times the sum of the arithmetic average roughnesses, so roughness effects are negligible and the lubricant can be modelled as a continuum between smooth surfaces. [^R0455]

### Importance
- The lubrication regime is the most important factor governing friction, product surface finish and tooling wear in metal forming. [^R0456][^R0456]
- Failing to recognise that different regimes occur leads to most problems in modelling lubrication processes. [^R0455]

### Friction trend across regimes
- Friction rises sharply on transition from thick film through thin film and mixed regimes to boundary regime. [^R0456][^R0456]

### Deep drawing
- Deep drawing is discussed as operating in the boundary or mixed lubrication regime, while thick film lubrication applies at larger film thickness. [^R0456]

# Equations
The thick film criterion relates mean film thickness $h$ to arithmetic average roughnesses $Ra_1$ and $Ra_2$ of the two surfaces: $h > 10\,(Ra_1 + Ra_2)$, where $h$ is mean lubricant film thickness and $Ra_1$, $Ra_2$ are the arithmetic average roughnesses of the two surfaces. [^R0456][^R0455]

# Practical guidance
- A constant friction factor or coefficient is inappropriate across regimes, so the regime must be identified before modelling. [^R0456][^R0456]

# Related concepts

- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [thick film lubrication](/tribology/thick-film-lubrication.md)
- [friction](/tribology/friction.md)
- [film thickness](/tribology/film-thickness.md)
- [friction stress](/tribology/friction-stress.md)
- [reynolds equation](/tribology/reynolds-equation.md)
- [lubricant viscosity](/tribology/lubricant-viscosity.md)
- [thin film lubrication](/tribology/thin-film-lubrication.md)
- [mixed lubrication](/tribology/mixed-lubrication.md)
- [boundary lubrication](/tribology/boundary-lubrication.md)
- [galling](/tribology/galling.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 163
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 157, 158, 176, 178, 194, 410
