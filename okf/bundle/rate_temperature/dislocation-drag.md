---
type: Model
title: dislocation drag
description: Dislocation drag is a high-velocity resistance to dislocation motion that adds a strain-rate-dependent strengthening stress, important at extreme strain rates.
tags:
- dislocation drag
- strain rate
- mobile dislocation density
- plastic flow
- isentropic compression
- copper
sources:
- id: R0366
  resource: /references/R0366.md
  title: At extreme strain rates, pure metals thermally harden while alloys thermally soften
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Dislocation drag is the resistance to dislocation motion, arising from dislocation-phonon interaction, that becomes significant at high dislocation velocities. It acts as a strengthening contribution that grows with strain rate and falls as mobile dislocation density rises. Under uniform loading, dislocations can approach an upper limiting velocity, and drag then limits plastic flow.

# Key facts

### Dependence on strain rate and density
- The drag stress grows with strain rate and falls as mobile dislocation density rises, so it matters most at extreme strain rates [^R0366]
- Strengthening from drag is proportional to strain rate and inversely proportional to mobile dislocation density [^R0366]

### Isentropic compression of copper
- In isentropic compression (ICE) tests of copper, higher flow stresses arise because the residual dislocation density must carry the load by moving at upper limiting, drag-resisted velocities [^R0374]
- A drag coefficient of about 5.6 times 10^5 MPa s K^-1 was obtained from the linear slope for copper, consistent with an earlier estimate [^R0374]

# Equations
- Drag stress: $\sigma_d = \frac{B_d \dot{\varepsilon}}{\rho_m b^2}$, where $\sigma_d$ is the drag stress, $B_d$ the drag coefficient, $\dot{\varepsilon}$ the strain rate, $\rho_m$ the mobile dislocation density, and $b$ the Burgers vector magnitude [^R0366]
- Drag-controlled flow stress at upper limiting dislocation velocity: $\sigma^{*} \approx \frac{\mu^2 c_0}{\rho b^2}\dot{\varepsilon}$, where $\sigma^{*}$ is the flow stress, $\mu$ the shear modulus, $c_0$ the drag coefficient, $\rho$ the dislocation density, $b$ the Burgers vector magnitude, and $\dot{\varepsilon}$ the strain rate; it gives a linear dependence on strain rate [^R0374]

# Related concepts

- [phonon drag](/rate_temperature/phonon-drag.md)
- [anti-thermal hardening](/rate_temperature/anti-thermal-hardening.md)
- [dislocation generation](/hardening_microstructure/dislocation-generation.md)
- [isentropic compression experiment](/testing_characterisation/isentropic-compression-experiment.md)
- [thermal activation strain rate analysis](/rate_temperature/thermal-activation-strain-rate-analysis.md)

[^R0366]: At extreme strain rates, pure metals thermally harden while alloys thermally soften (2025), p. 4
[^R0374]: High strain rate properties of metals and alloys (2008), p. 16, 17, 20
