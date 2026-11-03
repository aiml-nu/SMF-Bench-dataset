---
type: Phenomenon
title: boundary lubrication
description: Lubrication regime where little or no lubricant film separates sliding surfaces, so friction and wear are governed by asperity contact and surface or lubricant chemistry rather than bulk viscosity.
tags:
- tribology
- friction
- lubrication
- asperity contact
- sheet metal forming
- boundary film
sources:
- id: R0022
  resource: /references/R0022.md
  title: Friction and Wear Interdisciplinary Workshop
- id: R0029
  resource: /references/R0029.md
  title: 'Interface modeling: friction and wear'
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0458
  resource: /references/R0458.md
  title: Direct Observation of Contact Behaviour to Interpret the Pressure Dependence of the Coefficient of Friction in Sheet Metal Forming
- id: R0459
  resource: /references/R0459.md
  title: Tribology of flat contacts and its application in deep drawing
- id: R0470
  resource: /references/R0470.md
  title: 'Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime'
- id: R0474
  resource: /references/R0474.md
  title: Galling phenomena in metal forming
- id: R0476
  resource: /references/R0476.md
  title: Lubrication (AHSS Application Guidelines)
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Boundary lubrication is the regime in which the normal load is carried mainly or entirely by contacting surface asperities, with little or no lubricant film separating the surfaces. In this regime the nature of the sliding interface controls friction and wear, and chemical reaction with the surface plays a major role. Friction is governed by adhesion and ploughing, and by the strength of a thin boundary film, rather than by bulk viscosity or hydrodynamic pressure. [^R0022][^R0470][^R0490][^R0455]

# Key facts

### Definition and load carrying
- Boundary lubrication applies when the normal load is totally carried by contacting surface asperities and hydrodynamic stresses do not affect friction. [^R0470]
- Hydrodynamic pressure buildup is negligible, so contact load is transmitted mainly by mechanical asperity contact. [^R0029]
- It is defined as the condition where the nature of the sliding interface influences friction and wear; mixed lubrication falls within this category. [^R0022]
- Lubricant starvation means only boundary lubrication is present. [^R0470]

### Friction mechanisms and chemistry
- Friction is mainly described by adhesion and ploughing between asperities; Challen and Oxley models combine both effects. [^R0470]
- Boundary lubricants such as fatty acids, and organic sulfur, phosphorus and chlorine compounds, react with metal to form very thin tightly adherent films that reduce adhesion between surfaces. [^R0456]
- Chemical reactions between the bearing surface and lubricant or atmosphere play an important role in boundary lubrication and most forms of wear. [^R0022]
- In boundary lubrication bulk viscosity matters little; adsorption and physio-chemical reactions between lubricant and metal control friction. [^R0455]
- Viscosity plays a secondary role, where chemical reactivity with the metal is more important. [^R0490]
- The boundary coefficient of friction depends on surface and lubricant properties other than viscosity. [^R0476]
- Surface coatings that reform rapidly can prevent direct metal-to-metal contact. [^R0455]

### Film behaviour and wear
- Boundary films form rapidly on clean surfaces; wear rate depends on how fast films are rubbed off or desorbed by excess temperature. Friction and wear become high once the film is destroyed. [^R0490]
- Typical boundary coefficient of friction ranges from 0.1 to 0.4, depending on film strength and thickness. [^R0490]
- For clean surfaces with perfect adhesion at junctions, the coefficient of friction would be about 0.2 under light loads. [^R0456]
- Pure boundary lubrication usually gives friction and wear intolerable for production sheet metal forming, but it is important during start-up or when debris causes surface contact. [^R0456]
- Seizure and galling can be described by boundary lubrication friction concepts; smoothing the tool surface moves the contact toward fluid lubrication. [^R0474]

### Pressure dependence
- At low average pressure (about 19 to 45 MPa) the lubricant flows freely out of the interface gap, so no lubricant pressure builds up and the nominal friction coefficient is constant. [^R0458]
- The Bowden and Tabor model explains this constant low-pressure friction: real shear stress over real contact area is roughly constant. [^R0458]
- Increasing nominal contact pressure increases real contact area and reduces the effective attack angle of ploughing contact patches, lowering the friction coefficient. [^R0470]
- When mean pressure exceeds the indentation pressure of the softer surface, the contact fraction approaches unity and friction stress approaches the boundary film shear strength, so the coefficient falls with pressure. [^R0456]
- For steel, the boundary friction coefficient generally decreases with increasing pressure, because actual contact area grows less than proportionally with pressure due to work hardening. [^R0459]
- For aluminium the boundary coefficient of friction increases with increasing pressure; true boundary lubrication is hard to reach in tests. [^R0459]
- Note the trends disagree between materials: steel and coated steel decrease with pressure, while aluminium increases with pressure. [^R0459]

### Coatings
- For coated steel, softer coatings make boundary friction increase, and the coefficient decreases with pressure, notably for soft coatings. [^R0459]
- Soft coatings give higher boundary friction than hard coatings because soft materials form larger actual contact areas. [^R0459]

### Forming context
- In high-strength steel forming, high interface pressure, sliding and expanding surfaces cause lubricant starvation, making boundary lubrication important to prevent film failure, adhesion and galling. [^R0476]
- High boundary friction occurs near the free edges of the strip and where the blank loses contact with the tooling when lubricant pressure is low. [^R0470]
- Paper B studies a boundary-lubricated rolling and sliding contact modeled with an elastic foundation model. [^R0029]

# Equations
- Boundary friction coefficient with lubricant film: $\mu = \tau_b / p_i$, where $\mu$ is the coefficient of friction, $\tau_b$ is the boundary film shear strength, and $p_i$ is the indentation pressure of the softer surface. [^R0456]
- Boundary contact model: $F_n = p_{re} A_{re}$, $F_t = \tau_{re} A_{re}$, $\mu_{re} = \tau_{re}/p_{re}$, where $F_n$ is normal force, $F_t$ tangential force, $p_{re}$ real contact pressure, $\tau_{re}$ real shear stress, $A_{re}$ real contact area, and $\mu_{re}$ apparent boundary coefficient on the real contact zone. [^R0458]
- Simple empirical friction model: $\mu = \tau_M / (a + bP)$, where $\tau_M$ is a shear stress term, $a$ and $b$ are constants, and $P$ is apparent pressure; the actual area fraction $\alpha = a + bP$ grows less than proportionally with pressure. [^R0459]

# Practical guidance
- Boundary lubrication is usually unacceptable for production sheet metal forming, but it matters during start-up or when debris causes surface contact. [^R0456]
- Smoothing the tool surface moves the contact toward fluid lubrication, reducing seizure risk. [^R0474]
- In simulation, when lubricant starvation is present, the boundary friction model can be used directly without mixed lubrication interface elements, increasing simulation time by less than 3% compared to a Coulomb model. [^R0470]

# Related concepts

- [mixed lubrication](/tribology/mixed-lubrication.md)
- [stribeck curve](/tribology/stribeck-curve.md)
- [galling](/tribology/galling.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [tribochemical reaction](/tribology/tribochemical-reaction.md)
- [elastohydrodynamic lubrication](/tribology/elastohydrodynamic-lubrication.md)
- [oxygen and water as lubricity additives](/tribology/oxygen-and-water-as-lubricity-additives.md)
- [elastic foundation model](/process_design_simulation/elastic-foundation-model.md)
- [hydrodynamic lubrication](/tribology/hydrodynamic-lubrication.md)
- [indentation pressure](/testing_characterisation/indentation-pressure.md)
- [real contact area](/tribology/real-contact-area.md)
- [hydrostatic-boundary lubrication](/tribology/hydrostatic-boundary-lubrication.md)

[^R0022]: Friction and Wear Interdisciplinary Workshop (1968), p. 17, 27
[^R0029]: Interface modeling: friction and wear (2009), p. 3, 15, 19
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 198
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 167, 171, 172
[^R0458]: Direct Observation of Contact Behaviour to Interpret the Pressure Dependence of the Coefficient of Friction in Sheet Metal Forming (1995), p. 3
[^R0459]: Tribology of flat contacts and its application in deep drawing (1997), p. 2, 85, 98, 99
[^R0470]: Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime (2015), p. 1, 10, 13, 15
[^R0474]: Galling phenomena in metal forming (2021), p. 10, 12
[^R0476]: Lubrication (AHSS Application Guidelines) (2021), p. 3
[^R0490]: Roll Forming Handbook (2005), p. 194
