---
type: Test Method
title: ring compression test
description: Ring compression test is a bulk forming friction test that infers friction from the change in inner diameter of a compressed ring.
tags:
- friction
- ring compression
- bulk forming
- friction factor
- calibration
- lubrication
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0353
  resource: /references/R0353.md
  title: Simulation of metal forming - Visualization of invisible phenomena in the digital era
- id: R0469
  resource: /references/R0469.md
  title: Tribology in metal forming at elevated temperatures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The ring compression test compresses a flat ring between flat dies, usually lubricated, and infers friction from the change in its inner hole diameter. It is one of the most common friction measurement methods in metal forming and is normally used to determine friction coefficients in bulk forming, including at high temperature. Its results depend on the friction level, so the inner diameter change serves as the friction indicator.

# Key facts

### Principle and behaviour
- In a frictionless ring compression the inner hole diameter increases; as friction rises the hole first stays constant and then decreases, with metal flowing inward [^R0317]
- The test measures friction from changes in ring proportions, with the inner diameter changing according to the friction level [^R0317]
- The test usually gives reasonable friction values for a given material pair [^R0317]

### Specimen geometry
- Commonly used ring proportions for friction testing are OD0:ID0:h0 = 6:3:2, 6:3:1 or 6:3:0.5 [^R0317]
- A hot test of Ti-6Al-4V used a 5 mm thick ring with 15 mm outer and 7.5 mm inner diameter [^R0469]

### Uses
- Friction model parameters in bulk forming are usually calibrated with a ring compression test or an upsetting test [^R0353]
- Ring compression was used to calibrate friction models by comparing measured and simulated ring deformation [^R0353]
- Ring compression was used to rank lubricants and coatings for warm forging of magnesium alloy ZK60 against a tungsten carbide tool at 200 °C; alcohol and sulfur EP lubricants outperformed others and a DLC coating gave low friction [^R0469]
- Graphite powder dispersed in engine oil was effective as a lubricant in ring compression tests below 800 °C [^R0469]

### Hot testing results
- In a hot ring compression test of Ti-6Al-4V run at strain rates of 0.05 to 15 per second and 750 to 1000 °C, the friction factor increased with temperature and decreased with strain rate [^R0469]

### Limitations
- Ring compression is easy and widely used but does not give a direct dependence of friction on contact pressure, sliding distance and speed [^R0353]
- Groche et al. classified bulk friction test stands into seven types, including ring compression, double cup extrusion, pin-on-disc and upsetting sliding test [^R0469]

# Equations
- $ID = f(\mu, r)$: final inner diameter depends on the Coulomb friction coefficient $\mu$ and height reduction $r$ [^R0317]
- $ID = f(m, r)$: final inner diameter depends on the Tresca friction factor $m$ and height reduction $r$ [^R0317]

# Practical guidance
- Use ring proportions of 6:3:2, 6:3:1 or 6:3:0.5 (OD0:ID0:h0) for friction testing [^R0317]
- Use graphite powder dispersed in engine oil as a lubricant for ring compression tests below 800 °C [^R0469]

# Related concepts

- [friction factor](/tribology/friction-factor.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [tresca friction](/tribology/tresca-friction.md)
- [coulomb friction](/tribology/coulomb-friction.md)
- [friction](/tribology/friction.md)
- [bulk-metal forming](/plasticity/bulk-metal-forming.md)
- [graphite lubricant](/tribology/graphite-lubricant.md)
- [DLC coating](/tribology/diamond-like-carbon-coating.md)
- [tribometer](/testing_characterisation/tribometer.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 161, 162, 163, 467, 473
[^R0353]: Simulation of metal forming - Visualization of invisible phenomena in the digital era (2022), p. 10
[^R0469]: Tribology in metal forming at elevated temperatures (2015), p. 15, 18, 19
