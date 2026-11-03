---
type: Test Method
title: pin-on-disc test
description: A standard laboratory sliding wear and friction test in which a stationary pin is pressed against a rotating disc, used to measure friction coefficient and wear, including at elevated temperature.
tags:
- tribology
- friction
- wear
- pin on disc
- sliding test
- hot stamping
aliases:
- pin on disc test
sources:
- id: R0026
  resource: /references/R0026.md
  title: Wear Patterns and Laws of Wear - A Review
- id: R0438
  resource: /references/R0438.md
  title: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components
- id: R0469
  resource: /references/R0469.md
  title: Tribology in metal forming at elevated temperatures
- id: R0473
  resource: /references/R0473.md
  title: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The pin-on-disc test is a conventional sliding wear and friction test in which a stationary pin is pressed against a rotating disc. It is widely regarded as the most commonly used method to determine friction coefficient and wear during sliding [^R0438]. High-temperature versions are used to study tool steel against aluminium [^R0469], although its point contact is unlike hot stamping contact [^R0473].

# Key facts

### Test principle and wear
- A stationary pin is pressed against a rotating disc, and wear particles appear inside and outside the wear track [^R0026].
- The test is used to determine wear versus pressure and sliding distance [^R0026].
- Assuming 90% of friction power becomes heat and 10% drives pin wear, the pin wear intensity satisfies i_p = 0.1 mu_p / (rho_p * epsilon_p) [^R0026].
- Example abraded pin mass after 4 s with a pin cross-section of 200e-6 m^2 was 2.12e-6 kg for steel, 12.07e-6 kg for aluminium and 130.5e-6 kg for tin [^R0026].

### Friction and temperature
- Ball-on-disc and block-on-disc tests of tool steels against AA7475 and AA6082 aluminium gave dry friction coefficients rising with temperature, e.g. 0.40 to 0.70 at 25 °C and 1.10 to 1.60 at 450 °C for H-11 against AA7475 [^R0469].
- Vergne et al. at 950 °C found two friction regimes: low variation from oxide on the pin before sliding, and large variation from oxide growth during sliding [^R0469].
- Zhu et al. at 900 °C divided pin wear in hot rolling into three stages: thin oxide reduces friction, oxide growth increases friction, and critical oxide thickness generates wear debris [^R0469].
- Ghiotti et al. used a high temperature chamber (500-800 °C) and found friction decreased with temperature at 5 MPa contact pressure and with pressure at 500 °C [^R0469].
- In hot stamping pin-on-disc tests, the friction coefficient decreases as stamping temperature increases, attributed to reduced shear strength of the coating [^R0473].

### Lubrication and anisotropy
- Under boundary lubrication, the friction mechanism between sheet and die is mainly abrasive and plowing wear with slight adhesive wear [^R0473].
- The friction coefficient is typically higher when the sliding direction is parallel to the grinding lay; frictional anisotropy is more apparent at low sliding speed [^R0473].

# Equations
- Abraded mass of pin: $m_{pin} = \rho_p i_p p_n V A_p t$, where $\rho_p$ is density, $i_p$ wear intensity, $p_n$ normal pressure, $V$ sliding velocity, $A_p$ contact cross-section, $t$ time [^R0026].
- Energy split of friction power: $-0.9\, p_t V = q_f$ and $-0.1\, p_t V = \rho_p v^{+}\epsilon_p$, where $p_t$ is friction force, $V$ sliding velocity, $v^{+}$ wear velocity, $\epsilon_p$ internal energy per mass of wear debris, and $q_f$ heat flux [^R0026].
- Apparent pressure in flat pin test: $p_c = \frac{4F_N}{\pi b_f^2}$, where $p_c$ is apparent pressure, $F_N$ normal force, $b_f$ friction band width (taken as contact diameter) [^R0473].

# Practical guidance
- Friction coefficient and wear behaviour depend strongly on temperature and oxide thickness at the pin, so test conditions should be chosen with these effects in mind [^R0469][^R0469].

# Related concepts

- [friction coefficient](/tribology/friction-coefficient.md)
- [archard law of wear](/quality_defects/archard-law-of-wear.md)
- [wear intensity coefficient](/quality_defects/wear-intensity-coefficient.md)
- [friction heating](/rate_temperature/friction-heating.md)
- [hot strip drawing test](/testing_characterisation/hot-strip-drawing-test.md)
- [tool steel](/tooling_equipment/tool-steel.md)
- [aluminium alloy](/economics_sustainability/aluminium-alloy.md)
- [coating](/tribology/coating.md)
- [tribometer](/testing_characterisation/tribometer.md)
- [oxide scale](/quality_defects/oxide-scale.md)
- [glaze layer](/tribology/glaze-layer.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)

[^R0026]: Wear Patterns and Laws of Wear - A Review (2006), p. 23, 24, 25
[^R0438]: A review on forming techniques for manufacturing lightweight complex-shaped aluminium panel components (2018), p. 18
[^R0469]: Tribology in metal forming at elevated temperatures (2015), p. 9, 11, 22
[^R0473]: Recent Developments and Trends in the Friction Testing for Conventional Sheet Metal Forming and Incremental Sheet Forming (2020), p. 10, 11
