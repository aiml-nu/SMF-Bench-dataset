---
type: Test Method
title: microcompression
description: Uniaxial compression of micron-scale crystal pillars with a flat punch to resolve intermittent plasticity at controlled displacement rates.
tags:
- microcompression
- micropillar
- dislocations
- intermittent plasticity
- nanoindentation
- flow stress
sources:
- id: R0011
  resource: /references/R0011.md
  title: Intermittent Plasticity in the Presence of Complex Microstructures
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Microcompression is the uniaxial compression of micron-scale crystals, typically pillars milled from a single crystal or grain, used to study intermittent plasticity under controlled conditions [^R0011]. A flat-ended punch, often in a nanoindenter, is pressed onto the microcrystal at a set displacement rate so that discrete dislocation events can be resolved [^R0011]. The method is used to measure intermittent slip and flow stress at small scales, including in situ with a camera or SEM [^R0011].

# Key facts

### Loading and rates
- The displacement rate must be slow enough to resolve absolute dislocation displacement during intermittent events [^R0011].
- Typical displacement rates were 0.6 or 6 nm/s, corresponding to strain rates of 1e-4 or 1e-3 1/s on a 6000 nm tall sample, several orders of magnitude below the average dislocation velocity during events [^R0011].
- Experiments were run until about 25% strain (1500 nm on a 6000 nm crystal), with several experiments done one after another on the same sample [^R0011].

### Alignment and contact
- Tip-to-crystal centering precision is about plus or minus 1 micrometre; the tip must contact near the crystal centre [^R0011].
- A repeated elastic loading series reveals contact with the crystal rather than the bulk, because the crystal is roughly an order of magnitude less stiff [^R0011].

### Specimen geometry
- The standard microcrystal is a cylinder 2 micrometre in diameter and 6 micrometre tall, separated from bulk by a crater of 25 to 35 micrometre diameter [^R0011].
- Taper is acceptable below 1.5 degrees [^R0011].
- Microcrystals were milled from grains oriented close to [001] (misorientation at most 5 degrees, corrected in Schmid factor calculations) [^R0011].

### Statistics and variants
- Micron-scale strength scatter is large, so the critical resolved shear stress for each microstructure was averaged over more than ten microcrystals of 2 and 5 micrometre diameter [^R0011].
- In situ microcompression of ceramic microcrystals used a flat-punch tip of 150 micrometre diameter on a standard load cell with a high-frame-rate camera to capture buckling and fracture of bulk metallic glass hooks [^R0011].

# Equations
- Taper angle: $\alpha_{taper} = \tan^{-1}\frac{D_2 - D_1}{2h}$, where $\alpha_{taper}$ is the taper angle, $D_1$ the top diameter, $D_2$ the bottom diameter and $h$ the height of the microcrystal [^R0011].

# Practical guidance
- Use a displacement rate slow enough to resolve absolute dislocation displacement during intermittent events [^R0011].
- Centre the tip on the crystal to within about plus or minus 1 micrometre and confirm contact with the crystal using a repeated elastic loading series [^R0011].
- Accept microcrystals with taper below 1.5 degrees [^R0011].
- Average critical resolved shear stress over more than ten microcrystals because of large scatter [^R0011].

# Related concepts

- [nanoindentation](/testing_characterisation/nanoindentation.md)
- [dislocation avalanche](/plasticity/dislocation-avalanche.md)
- [displacement rate](/rate_temperature/displacement-rate.md)
- [focused ion beam milling](/tooling_equipment/focused-ion-beam-milling.md)
- [size effect](/plasticity/size-effect.md)
- [critical resolved shear stress](/plasticity/critical-resolved-shear-stress.md)
- [intermittent plasticity](/plasticity/intermittent-plasticity.md)
- [finite sample size effect](/plasticity/finite-sample-size-effect.md)

[^R0011]: Intermittent Plasticity in the Presence of Complex Microstructures (2022), p. 23, 24, 31, 32, 89, 95, 107
