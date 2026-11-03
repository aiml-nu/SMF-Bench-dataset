---
type: Property
title: friction factor
description: Dimensionless Tresca-type friction parameter m giving interface friction stress as a fixed fraction of workpiece shear strength, independent of pressure.
tags:
- friction
- tribology
- tresca friction factor
- lubrication
- sheet metal forming
- bulk forming
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0459
  resource: /references/R0459.md
  title: Tribology of flat contacts and its application in deep drawing
- id: R0469
  resource: /references/R0469.md
  title: Tribology in metal forming at elevated temperatures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The friction factor m is a dimensionless friction parameter describing die-workpiece interface shear. In the constant friction factor model, friction stress is a fixed fraction m of the workpiece flow shear strength, independent of contact pressure, and m ranges from 0 (frictionless) to 1 (sticking) [^R0317][^R0455][^R0456]. In deep drawing it is defined from the punch force versus blankholder force relation [^R0459].

# Key facts

### Definition and model
- Friction stress equals m times the shear strength of the workpiece, usually taken as a mean value allowing for strain hardening [^R0455][^R0456].
- Because friction stress is independent of pressure, plasticity analyses are simpler than with a coefficient of friction model [^R0455][^R0456].
- For a plastic solid lubricant film, m equals the ratio of lubricant shear strength to workpiece shear strength [^R0455].
- In FEM and cylinder compression simulations, m is varied from 0 to 1, with m = 1 representing sticking [^R0317].

### Measurement in deep drawing
- The friction factor is one half the slope of the punch force versus blankholder force graph and can be measured from deep drawing tests [^R0459].
- In a rough first approximation the friction factor equals the blankholder coefficient of friction [^R0459].
- Steel, large cylindrical cups: friction factor about 0.05 to 0.13 under rich lubrication and about 0.09 to 0.14 under poor lubrication (linear regression values) [^R0459].
- Aluminium, large cylindrical cups, rich lubrication: about 0.004 to 0.06, lower for EDT than EBT roughness and lower at high punch speed than at low speed [^R0459].
- Under the applied conditions, aluminium friction factors were much lower than steel, indicating a much lower friction coefficient for aluminium [^R0459].

### Measurement in plane strain and ring tests
- In the plane strain compression test with graphite lubrication, m = 0.35 gave good agreement between experimental and simulated surface ring patterns [^R0317].
- Hot ring compression of Ti-6Al-4V with graphite lubrication: m rose with temperature and fell with strain rate [^R0469].
- Hot ring compression of Ti-6Al-4V with graphite gave m from 0.22 to 0.95 at 750 to 1000 °C [^R0469].

# Equations
- Friction stress: $\tau_f = m\,\tau_w$, where $\tau_f$ is the interface friction stress, $m$ the friction factor, and $\tau_w$ the workpiece shear strength [^R0455][^R0456].
- Deep drawing definition: $m = \frac{1}{2}\frac{\partial F_P}{\partial F_B} \approx \mu_{bl}$, where $F_P$ is punch force, $F_B$ blankholder force, and $\mu_{bl}$ the blankholder coefficient of friction [^R0459].

# Practical guidance
- Use m = 1 as the upper (sticking) bound in simulations and m between 0 and 1 for intermediate friction [^R0317].
- Lubrication strongly affects m: rich lubrication lowered steel and aluminium deep drawing factors relative to poor lubrication for steel [^R0459].

# Related concepts

- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [inverse modeling](/process_design_simulation/inverse-modeling.md)
- [plane strain compression test](/testing_characterisation/plane-strain-compression-test.md)
- [surface ring pattern friction test](/testing_characterisation/surface-ring-pattern-friction-test.md)
- [sticking friction](/tribology/sticking-friction.md)
- [plasticity](/plasticity/plasticity.md)
- [punch force](/process_design_simulation/punch-force.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [lubrication](/tribology/lubrication.md)
- [ring compression test](/testing_characterisation/ring-compression-test.md)
- [friction coefficient](/tribology/friction-coefficient.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 51, 55, 211, 212
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 175, 176
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 170, 171
[^R0459]: Tribology of flat contacts and its application in deep drawing (1997), p. 15, 31, 46
[^R0469]: Tribology in metal forming at elevated temperatures (2015), p. 19, 22
