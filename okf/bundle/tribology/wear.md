---
type: Defect
title: wear
description: Wear is the gradual loss or displacement of material from sliding solid surfaces, which changes friction, contact geometry and component life.
tags:
- wear
- friction
- tribology
- sliding contact
- tool life
- asperity fatigue
sources:
- id: R0020
  resource: /references/R0020.md
  title: Empirical relationship between interfacial shear stress and contact pressure in micro- and macro-scale friction
- id: R0026
  resource: /references/R0026.md
  title: Wear Patterns and Laws of Wear - A Review
- id: R0027
  resource: /references/R0027.md
  title: Characterization and Modeling of Engineering Friction and Wear with LS-DYNA
- id: R0028
  resource: /references/R0028.md
  title: 'Characterization and Modeling of Friction and Wear: An Overview'
- id: R0029
  resource: /references/R0029.md
  title: 'Interface modeling: friction and wear'
- id: R0463
  resource: /references/R0463.md
  title: Contact pressure evolution and its relation to wear in sheet metal forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Wear is the gradual removal or displacement of material from solid surfaces in contact and sliding, caused by mechanical action during relative motion. It cannot be totally prevented, only reduced. Wear changes surface friction and contact properties, and is one of the major causes of machine component damage alongside fracture, fatigue and corrosion. [^R0026][^R0029]

# Key facts

### Occurrence and consequences
- Wear is inconspicuous and insidious compared with sudden breakage; high wear is typical of dry or marginally lubricated (mixed friction) contacts. [^R0026]
- Wear increases clearances, friction, dynamic loads, vibration and noise, and can make parts unusable even without stress-limit failure. [^R0026]
- Abrasive wear and contact fatigue are the most important wear types technologically; about 80-90% of machine element wear is estimated as abrasion and about 8% as fatigue wear. [^R0026]
- Significant surface wear changes friction and therefore overall contact properties; this is more likely when the two surfaces differ in hardness and/or surface roughness. [^R0027]
- Wear rate is conventionally defined as volume or mass lost per unit sliding distance. [^R0029]

### Wear regimes and mechanisms
- Mild wear gives smooth surfaces with minimal plastic deformation and is desired since it allows running-in; severe wear gives rough, scored surfaces with extensive plastic deformation, is associated with seizure, and is usually unacceptable. [^R0029]
- Dominant wear mechanisms include adhesive, abrasive, oxidative, delamination, fatigue and fretting wear; several often act simultaneously. [^R0029]
- Material may leave as debris or transfer to the other surface. [^R0029]

### Influencing factors
- Wear is driven by frictional heat generated during sliding; higher normal load and higher linear velocity produce more friction heat. [^R0027]
- Wear between ATD rubber and roof liner started at about 850 mm/s for a 4 N load and at about 550 mm/s for a 17 N load, so higher normal load lowers the onset velocity. [^R0027]
- Surface patterns or textile roughness on roof liner and plastic fascia increase roughness and cause wear, mainly on the rubber side. [^R0027]
- Wear rate was found to be very sensitive to maximum contact pressure. [^R0463]

### Energy-based asperity fatigue model
- Wear is modelled by a local fatigue law: asperities break off when energy accumulated from repeated elastic-plastic deformation exceeds a threshold. [^R0028]
- Simulations show a running-in phase followed by an approximately linear trend between wear volume and energy dissipated in the contact. [^R0028]
- Ball-on-disc experiments with nylon, steel and ceramic balls on hard steel showed quasi-linear wear volume versus dissipated energy relations with nonzero intercepts (energy thresholds), except alumina on steel. [^R0028]

### Empirical wear law
- Typical fitted values are m of 2 to 3 (m at least 1) and n at most 1, so peak loads have a strong influence on wear. [^R0463]

### Constant-coefficient friction relation
- The empirical linear relation between shear stress and pressure with a constant coefficient is valid only when there is no wear, because wear changes chemistry and contact geometry dynamically. [^R0020]

# Equations
- Empirical wear law: $W = K L^{m} S^{n}$ [^R0463]
  - $W$: wear rate
  - $K$: wear coefficient
  - $L$: normal load
  - $S$: sliding distance
  - $m$, $n$: empirical exponents (typically $m$ of 2 to 3, $m \geq 1$, $n \leq 1$)

# Practical guidance
- Accurate prediction of peak contact pressure is needed for tool life estimation, because wear rate is very sensitive to it. [^R0463]
- Wear is preferable in its mild form, since mild wear allows running-in; severe wear is usually unacceptable. [^R0029]

# Related concepts

- [vapor phase lubrication](/tribology/vapor-phase-lubrication.md)
- [amontons law of friction](/plasticity/amontons-coulomb-friction.md)
- [abrasive wear](/tribology/abrasive-wear.md)
- [surface fatigue](/formability_failure/surface-fatigue.md)
- [archard law of wear](/quality_defects/archard-law-of-wear.md)
- [wear profile](/testing_characterisation/wear-profile.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [wear debris third-body lubrication](/tribology/wear-debris-third-body-lubrication.md)
- [surface roughness](/quality_defects/surface-roughness.md)
- [asperity](/tribology/asperity.md)
- [energy dissipation](/tribology/energy-dissipation.md)
- [archard wear law](/tribology/archard-wear-law.md)

[^R0020]: Empirical relationship between interfacial shear stress and contact pressure in micro- and macro-scale friction (2021), p. 20
[^R0026]: Wear Patterns and Laws of Wear - A Review (2006), p. 1, 2, 3, 4, 5
[^R0027]: Characterization and Modeling of Engineering Friction and Wear with LS-DYNA (2017), p. 1, 5, 6
[^R0028]: Characterization and Modeling of Friction and Wear: An Overview (2011), p. 9, 10
[^R0029]: Interface modeling: friction and wear (2009), p. 21
[^R0463]: Contact pressure evolution and its relation to wear in sheet metal forming (2008), p. 1
