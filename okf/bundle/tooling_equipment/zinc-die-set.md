---
type: Equipment
title: zinc die-set
description: 'Kirksite zinc-alloy die sets: sand-cast, machined tooling for low-volume stamping that is cheap to make but wears quickly.'
tags:
- zinc die
- kirksite
- low volume stamping
- die cost
- tooling
- sand casting
sources:
- id: R0542
  resource: /references/R0542.md
  title: An Environmental and Cost Analysis of Stamping Sheet Metal Parts
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Zinc (kirksite) die sets are punch, die and blank holder sets cast in sand molds and then machined and finished. They are used for low-volume stamping. They are cheap to cast but wear quickly and are typically replaced after about 1000 parts [^R0542].

# Key facts

### Manufacture
- Cast at about 430 C in sand molds with up to 10 mm excess material on all sides, then CNC machined and hand finished [^R0542].

### Life and use
- Typically used by car companies for 1-2 years [^R0542].
- A zinc die is likely to need replacement after about 1000 parts [^R0542].

### Cost and scaling
- Die-set cost dominates the cost of small batch stamping [^R0542].
- For a 1.5 m2 part, the die set dominates cost for all batch sizes considered [^R0542].
- Die-set mass scales linearly with blank area, valid for blank sizes up to 4.5 m2 [^R0542].
- Die-set cost scales with blank area roughly as the expression below, valid for blank areas of 1 to 3.5 m2, with only weak correlation [^R0542].

# Equations
- Predicted cast zinc die mass: $M_{die}\,(\mathrm{kg}) = \alpha \frac{X}{a_{trim}}$, with $\alpha = 4590\ \mathrm{kg/m^2}$, where $X$ is blank area (m2) and $a_{trim}$ is the trim ratio (part mass divided by blank mass) [^R0542].
- Predicted zinc die-set cost: $C_{die}\,(\mathrm{USD}) = b \frac{X}{a_{trim}} + c$, with $b = 4840\ \mathrm{USD/m^2}$ and $c = 35270\ \mathrm{USD}$, where $X$ is blank area (m2) and $a_{trim}$ is the trim ratio [^R0542].

# Practical guidance
- Plan for replacement after about 1000 parts when using zinc dies [^R0542].

# Related concepts

- [stamping die](/tooling_equipment/sheet-metal-die.md)
- [sheet metal scrap](/economics_sustainability/sheet-metal-scrap.md)

[^R0542]: An Environmental and Cost Analysis of Stamping Sheet Metal Parts (2017), p. 2, 4, 7, 9
