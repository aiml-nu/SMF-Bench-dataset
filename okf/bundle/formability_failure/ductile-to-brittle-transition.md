---
type: Phenomenon
title: ductile-to-brittle transition
description: Temperature or strain-rate range over which bcc steel fracture changes abruptly from ductile yielding to brittle cleavage, controlled strongly by grain boundaries.
tags:
- ductile-brittle transition
- cleavage fracture
- bcc steel
- grain size
- strain rate
- fracture toughness
aliases:
- ductile to brittle transition
sources:
- id: R0050
  resource: /references/R0050.md
  title: 'Failure of Metals I: Brittle and Ductile Fracture'
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The ductile to brittle transition is the temperature range over which the fracture mode changes from ductile to brittle cleavage, with grain boundaries strongly controlling cleavage. In bcc steels it appears as an abrupt change from ductile yielding to brittle cleavage at low temperature or high strain rate. It is raised by higher strain rate and larger grain size.

# Key facts

### Fracture mechanism
- Secondary cracks are often arrested at grain boundaries below the fracture surface in the transition regime [^R0050]
- At low temperature cleavage is controlled by carbide microcrack initiation, while at higher temperature it is controlled by propagation of microcracks arrested at grain boundaries [^R0050]
- The surface energy for ferrite/ferrite cracking is strongly temperature dependent and can be 10 to 50 times the carbide/ferrite value of about 7 J/m2 [^R0050]

### Controlling variables
- The ductile-brittle transition temperature is raised to higher temperature at greater SHPB strain rate [^R0374]
- The ductile-brittle transition temperature is raised to higher temperature for larger polycrystal grain size [^R0374]
- Grain size refinement lowers the ductile-brittle transition temperature and increases fracture toughness, because the fracture stress increases more than the yield stress [^R0374]

# Equations
- $\sigma_c = a' \sigma_y(T,\dot{\varepsilon})$, where $\sigma_c$ is the cleavage fracture stress, $a'$ is the notch constraint factor, $\sigma_y$ is the temperature and strain-rate dependent yield stress, $T$ is temperature and $\dot{\varepsilon}$ is strain rate [^R0374]

# Practical guidance
- Refining grain size lowers the ductile-brittle transition temperature and raises fracture toughness [^R0374]

# Related concepts

- [cleavage fracture](/formability_failure/cleavage-fracture.md)
- [grain boundary crossing](/formability_failure/grain-boundary-crossing.md)
- [beremin model](/formability_failure/beremin-model.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [charpy impact test](/testing_characterisation/charpy-impact-test.md)
- [fracture toughness](/formability_failure/fracture-toughness.md)

[^R0050]: Failure of Metals I: Brittle and Ductile Fracture (2016), p. 10, 11
[^R0374]: High strain rate properties of metals and alloys (2008), p. 10, 11, 12
