---
type: Property
title: limit strain
description: The strain outside a localized neck at which sheet forming stops, lying between the instability strain and the fracture strain and raised by stabilizing factors.
tags:
- formability
- necking
- fracture
- forming limit
- sheet metal
- strain
sources:
- id: R0450
  resource: /references/R0450.md
  title: Experimental studies of necking and fracture limits of boron steel sheet under hot stamping conditions
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The limit strain is the major and minor strain pair at necking or fracture that defines the formability limit of a sheet. It is the strain outside the localized neck (groove) at which forming stops. It lies between the material instability strain and the fracture strain, and stabilizing factors raise it [^R0455][^R0456].

# Key facts
- The limit strain outside the groove can vary between the material instability strain and the fracture strain, depending on the intensity of stabilizing factors [^R0455][^R0456].
- At loss of stability, the limit strain outside the neck is significantly lower than the strain inside the neck [^R0455].
- Limit strain increases with sheet thickness [^R0455][^R0456].
- Thickness effect, as given in one note: partly because reduced tool pressure in the neck delays strain concentration [^R0455].
- Thickness effect, as given in another note: partly because tool pressure effects depend on the ratio of sheet thickness to punch radius [^R0456].
- The limit strain outside the groove can increase with strain-rate sensitivity, change of stress ratio in the groove, strain gradient along the groove, tool pressure and favorable friction [^R0456].

### Experimental examples (800 °C, 0.1 /s)
- Equi-biaxial tension: necking limit (minor, major) = (0.153, 0.346); fracture limit (minor, major) = (0.234, 0.532) [^R0450].
- Plane-strain tension: necking limit (minor, major) = (0.013, 0.371); fracture limit (minor, major) = (0.028, 0.574) [^R0450].

# Equations
- Limit strain pair: $(\varepsilon_2, \varepsilon_1)$ at necking or fracture, where $\varepsilon_1$ is the major strain and $\varepsilon_2$ the minor strain (values given above in (minor, major) order).

# Practical guidance
- Raise the limit strain by using stabilizing factors such as higher strain-rate sensitivity, favorable friction, greater sheet thickness and appropriate tool pressure, as the notes indicate [^R0455][^R0456].

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [necking](/formability_failure/necking.md)
- [fracture forming limit curve](/formability_failure/fracture-forming-limit-curve.md)
- [strain localization](/formability_failure/strain-localization.md)
- [instability strain](/formability_failure/instability-strain.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [tool pressure](/tooling_equipment/tool-pressure.md)

[^R0450]: Experimental studies of necking and fracture limits of boron steel sheet under hot stamping conditions (2022), p. 15, 18
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 225, 229, 233
[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 226, 227, 228, 229, 231
