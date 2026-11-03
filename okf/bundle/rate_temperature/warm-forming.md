---
type: Process
title: warm forming
description: Warm forming is sheet and plate forming at elevated temperature below recrystallisation or within a band of the absolute melting temperature, used to improve formability and reduce flow stress, springback and forming forces.
tags:
- warm forming
- formability
- flow stress
- springback
- aluminium
- magnesium
sources:
- id: R0138
  resource: /references/R0138.md
  title: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.)
- id: R0358
  resource: /references/R0358.md
  title: Recent Developments and Trends in Sheet Metal Forming
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
- id: R0421
  resource: /references/R0421.md
  title: 'Sheet metal forming of magnesium wrought alloys: formability and process technology'
- id: R0423
  resource: /references/R0423.md
  title: Tensile deformation behavior of aluminum alloys at warm forming temperatures
- id: R0430
  resource: /references/R0430.md
  title: Review of warm forming of aluminum-magnesium alloys
- id: R0435
  resource: /references/R0435.md
  title: 'Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling'
- id: R0439
  resource: /references/R0439.md
  title: Episode 14 - Forming and Hot Stamping - presentations from FAU Erlangen and Imperial College
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Warm forming is forming carried out at an elevated temperature, typically between about 0.35 and 0.55 of the absolute melting temperature of the metal and below the recrystallisation temperature. It is used to overcome low room-temperature formability and to reduce deformation stress. Its practical range depends on the material, for example about 200-300 C for aluminium and magnesium alloys.

# Key facts

### Temperature window
- Warm forming is usually carried out at 0.35Tm < T < 0.55Tm, where Tm is the absolute melting temperature; hot forming is above 0.55Tm [^R0358]
- Warm forming uses an elevated temperature below the recrystallisation temperature to overcome the low room-temperature formability of aluminium sheet [^R0430]
- Austenitic grades do not form secondary phases up to about 480 C (900 F), which sets the upper limit for warm forming of these grades [^R0138]
- Experiments indicate a 250 C lower bound for the warm forming range of aluminium, since enhanced total elongation becomes significant only above 250 C [^R0423]
- Typical warm forming temperatures for aluminium are 150-300 C; above 300 C the tempered microstructure deteriorates [^R0435]
- Warm forming of aluminum sheet is studied in the range of about 200 to 350 C [^R0423]
- Warm forming of Al-Mg alloys improves formability and surface quality, with the 200-300 C range giving the largest gains [^R0430]
- Magnesium sheet formability increases considerably in the 200 to 225 C range, depending on alloy composition, attributed to thermal activation of pyramidal slip planes [^R0421]
- Magnesium sheets show very good deep drawing formability in the 200 to 250 C range [^R0421]
- Warm forming at 200 to 600 C is reported to offer better shape accuracy, better stretch flange formability and lower press load than cold forming [^R0358]

### Effects on forming behaviour
- Warm forming improves formability by lowering yield stress, but requires higher forces than hot forming because of greater flow stress [^R0358]
- Warm forming lowers deformation stress significantly compared with room temperature forming [^R0406]
- Raising a high-strength steel from cold to warm forming at about 200 C reduced flow stress at a true plastic strain of 1 by roughly one third (stainless steel from about 1200 to 800 MPa; high nitrogen steel from about 1800 to 1500 MPa) [^R0439]
- Flow stresses of magnesium sheet decrease above about 200 C due to temperature-dependent relaxation [^R0421]
- Formability of Al-Mg alloy sheet increases with forming temperature [^R0430]
- Room temperature ductility of aluminum alloys can be improved by forming at cryogenic or elevated temperatures, and warm forming is preferred industrially because it gives greater productivity [^R0423]
- Ultra high strength steels and aluminium alloys have limited room temperature formability, so warm or hot forming is attractive for lightweight design [^R0439]

### Materials and applications
- Warm forming is used for stainless steels, aluminium alloys, magnesium alloys and dual-phase steels to reduce springback and forming forces [^R0358]
- In one reported case the flywheel plate was drawn and upset warm, with the blank heated to 800-850 C and dies at about 200 C [^R0406]

### Status
- Research on warm forming has been mostly at laboratory scale; no well-known procedure had been established for press shop production as of that review [^R0430]
- Warm forming has not become widespread mainly because heating the tooling and blank adds substantial complexity, while the formability gain from temperature is modest [^R0435]

# Equations
- $0.35\,T_m < T < 0.55\,T_m$ [^R0358], where $T$ is the forming temperature and $T_m$ is the absolute melting temperature of the metal.

# Practical guidance
- In warm forming set-ups the dies and blank holders are heated to about 200-300 C using electrical heating rods, and there is a risk of necking during heating and cooling [^R0430]
- The best formability results for Al-Mg sheet come from applying temperature gradients rather than uniform heating [^R0430]

# Related concepts

- [formability](/formability_failure/formability.md)
- [hot stamping](/hardening_microstructure/hot-stamping.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [flow stress](/plasticity/flow-stress.md)
- [hot forming](/plasticity/hot-forming.md)
- [sigma phase](/quality_defects/sigma-phase.md)
- [springback](/springback_residual/springback.md)
- [axial upsetting](/process_design_simulation/axial-upsetting.md)
- [magnesium wrought alloy](/plasticity/magnesium-wrought-alloy.md)
- [flow curve](/hardening_microstructure/flow-curve.md)
- [limiting drawing ratio](/formability_failure/limiting-drawing-ratio.md)
- [total elongation](/formability_failure/total-elongation.md)

[^R0138]: Practical Guidelines for the Fabrication of Austenitic Stainless Steels (2nd ed.) (2020), p. 36
[^R0358]: Recent Developments and Trends in Sheet Metal Forming (2020), p. 6, 7, 8
[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 49
[^R0421]: Sheet metal forming of magnesium wrought alloys: formability and process technology (2001), p. 1, 2
[^R0423]: Tensile deformation behavior of aluminum alloys at warm forming temperatures (2003), p. 1, 3
[^R0430]: Review of warm forming of aluminum-magnesium alloys (2008), p. 1, 6, 10
[^R0435]: Investigation of deformation and failure features in hot stamping of AA6082: Experimentation and modelling (2012), p. 1, 2
[^R0439]: Episode 14 - Forming and Hot Stamping - presentations from FAU Erlangen and Imperial College (2021), p. 1, 2
