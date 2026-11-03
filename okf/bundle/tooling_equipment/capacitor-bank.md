---
type: Equipment
title: capacitor bank
description: Energy storage bank that supplies the high-current discharge pulse in electromagnetic and electrohydraulic forming systems.
tags:
- capacitor bank
- energy storage
- electromagnetic forming
- electrohydraulic forming
- pulsed power
- switching
sources:
- id: R0428
  resource: /references/R0428.md
  title: High-Velocity Metal Forming
- id: R0432
  resource: /references/R0432.md
  title: 'Electromagnetic forming: A review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The capacitor bank is the energy store of electromagnetic and electrohydraulic forming systems and supplies the high-current discharge pulse. It is the typical energy store in electromagnetic forming machines because capacitive storage is the most economic option at the required energy level [^R0432]. Its characteristics depend on the coil design, and different coil approaches have different optimal capacitor bank characteristics [^R0428].

# Key facts

### Role and design
- The capacitor bank supplies the current pulse for electromagnetic and electrohydraulic forming [^R0428].
- Switch and buswork design affect efficiency and life of the system [^R0428].
- Low-inductance buswork is needed, with most system inductance placed in the forming coil and spark-free contacts [^R0428].

### Switching
- Mercury ignitron switches perform well but have limited life [^R0428].
- Silicon controlled rectifier switches can be inefficient and costly for high currents [^R0428].
- A diode in parallel passes only the first half-cycle of the damped current, which extends capacitor life but risks diode burnout if the current is too high [^R0428].

### Energy and voltage limits
- Maximum allowable charging energy is set by capacitance and maximum charging voltage [^R0432].
- Charging voltage is limited to about 20-25 kV for insulation reasons [^R0432].
- Small components are typically formed with machines of 6-20 kJ charging energy, while the largest reported machine had 240 kJ [^R0432].

# Equations
- $E_c = \tfrac{1}{2} C U^2$, where $E_c$ is the capacitor charging energy in joules, $C$ is the capacitance in farads, and $U$ is the charging voltage in volts [^R0432].

# Practical guidance
- Use low-inductance buswork, place most system inductance in the forming coil, and use spark-free contacts [^R0428].
- Consider a parallel diode to extend capacitor life, while keeping the current below the level that causes diode burnout [^R0428].

# Related concepts

- [electromagnetic forming](/tooling_equipment/electromagnetic-forming.md)
- [electrohydraulic forming](/tooling_equipment/electrohydraulic-forming.md)
- [tool coil](/tooling_equipment/tool-coil.md)
- [pulsed power generator](/tooling_equipment/pulsed-power-generator.md)

[^R0428]: High-Velocity Metal Forming (2006), p. 8, 9, 10
[^R0432]: Electromagnetic forming: A review (2011), p. 15, 18, 19
