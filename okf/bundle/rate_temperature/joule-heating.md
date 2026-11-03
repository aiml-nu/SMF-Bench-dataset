---
type: Phenomenon
title: joule heating
description: Heating of a conductor, such as a sheet or tool, by electric current flowing through or induced in it, which raises temperature during forming and related processes.
tags:
- joule heating
- electric current
- temperature
- electrically assisted forming
- induction heating
- thermal expansion
sources:
- id: R0356
  resource: /references/R0356.md
  title: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy
- id: R0432
  resource: /references/R0432.md
  title: 'Electromagnetic forming: A review'
- id: R0447
  resource: /references/R0447.md
  title: 'Single point incremental forming: state-of-the-art and prospects'
- id: R0546
  resource: /references/R0546.md
  title: Ecological and Economic Feasibility of Inductive Heating for Sustainable Press Hardening Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Joule heating is the generation of heat in a conductor when electric current flows through it or is induced in it. In sheet metal processing it is used for local heating, as in electric hot incremental forming, and it occurs as an unwanted side effect in other processes. The resulting temperature rise can cause thermal expansion and change flow behaviour. It is also the physical basis of induction heating of steel sheets.

# Key facts

### Effects during forming
- During a pulse the sample heats up by Joule effect, and thermal expansion causes a sudden drop in measured force at constant displacement [^R0356].
- Resistive heating of the workpiece and tool by induced currents reduces efficiency and can raise temperature enough to change flow behaviour [^R0432].
- In one study, Joule losses from induced eddy currents heated the workpiece by an estimated 320 C, which increased the fracture strain [^R0432].

### Temperature dependence on charge
- Peak sample temperature stayed at 300–350 K for pulses below 2000 A·ms/mm2 and rose almost linearly with charge to about 750 K near 6000 A·ms/mm2 [^R0356].

### Dependence on material and process
- Joule heating of the workpiece increases with decreasing electrical conductivity of the workpiece [^R0432].
- In electric hot incremental forming, current flows from the spindle through the sheet, heating it locally by resistive heating [^R0447].
- In induction heating, an induced current in the sheet produces temperature increase through Joule heating [^R0546].

# Equations
- Joule heating power per unit volume is not given in the notes.
- Charge density used in the pulse study: $Q$ in A·ms/mm2, where $Q$ is the current density integrated over pulse time [^R0356].

# Related concepts

- [electro-plastic effect](/rate_temperature/electro-plastic-effect.md)
- [recrystallization](/hardening_microstructure/recrystallization.md)
- [thermal expansion](/rate_temperature/thermal-expansion.md)
- [eddy current](/process_design_simulation/eddy-current.md)
- [electrical conductivity of workpiece](/process_design_simulation/electrical-conductivity-of-workpiece.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [electrically assisted forming](/rate_temperature/electrically-assisted-forming.md)
- [induction heating](/rate_temperature/induction-heating.md)

[^R0356]: Post-forming, electro-plastic effect internal stress reduction in AA5754 aluminium alloy (2022), p. 2, 8
[^R0432]: Electromagnetic forming: A review (2011), p. 16, 18
[^R0447]: Single point incremental forming: state-of-the-art and prospects (2018), p. 8
[^R0546]: Ecological and Economic Feasibility of Inductive Heating for Sustainable Press Hardening Processes (2023), p. 4
