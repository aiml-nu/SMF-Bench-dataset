---
type: Property
title: specific process energy
description: Energy consumed per unit of process output, split into a fixed stand-by part and a variable part that depends on throughput.
tags: []
sources:
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Energy consumed per unit of process output, split into a fixed stand-by part and a variable part that depends on throughput.

# Key facts

- Specific process energy is modelled as a fixed stand-by power term divided by throughput plus a constant energy per unit of material processed, so it falls toward the constant value as throughput rises.[^R0406]
- For discrete loading operations such as bending, the rate should be expressed as production cycles per hour rather than material volume, because the variable part depends on total cycle time.[^R0406]
- For bending, specific process energy as a function of throughput n in cycles/h was fitted as roughly 2500/n + 2.958 Wh/cycle for a 110 t hydraulic press-brake group and 200/n + 3.422 Wh/cycle for a 110 t all-electric press-brake.[^R0406]
- Specific process energy (SPE) is the electricity used by the main functionality of a machine-tool and is one of three resource categories in environmental assessment.[^R0406]

# Equations

- $B_{\text{elect}}=\frac{P_0}{\dot{v}}+k$ — Specific process energy: P_0 is fixed stand-by power (kW), \dot{v} is material processing rate (cm3/s), k is energy per volume (kJ/cm3).[^R0406]
- $B_{\text{elect}}=\frac{P_{idle}}{n}+q$ — Specific energy per discrete cycle: P_idle is idle power, n is throughput (cycles/h), q is cycle peak energy at set load and loading time.[^R0406]

# Related concepts

- [press brake](/tooling_equipment/press-brake.md)
- [life cycle assessment](/economics_sustainability/life-cycle-assessment.md)
- [environmental impact of metal forming](/economics_sustainability/environmental-impact-of-metal-forming.md)

[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 147, 148, 152, 153
