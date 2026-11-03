---
type: Operation
title: presence sensing device initiation
description: A press stroke initiation mode in which a presence sensing device detects the operator in the point-of-operation field and cycles a part revolution press, subject to safety distance, brake and inspection requirements.
tags:
- presence sensing
- PSDI
- part revolution press
- light curtain
- press safety
- stroke initiation
sources:
- id: R0527
  resource: /references/R0527.md
  title: 29 CFR 1910.217 - Mechanical power presses
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Presence sensing device initiation (PSDI) is a press stroke initiation mode in which a presence sensing device detects the operator's hand or body in the point-of-operation field and controls the press cycle. It is an operating mode in which a part revolution press is cycled by interrupting a presence sensing field. It is subject to strict control, brake, safety distance and inspection requirements.[^R0527]

# Key facts

### Application limits
- PSDI may be used only on part revolution presses, not on full revolution presses or presses where a person could enter and clear the sensing field into the hazardous area.[^R0527]
- PSDI must be implemented only with photo-electric light curtains unless an alternative is demonstrated as equally safe and validated by an OSHA-recognized third-party organization.[^R0527]

### Mode restrictions
- Die setting and maintenance must not be done in PSDI mode, and production must not be done in inch mode.[^R0527]
- Die setting and set-up must not be done in presence sensing mode; a separate manual cycle initiation means is required for die setting.[^R0527]

### Guarding and barriers
- Barriers must be fixed to the press frame or bolster where personnel could pass completely through the presence sensing field and reach the point of operation undetected; alternatively, supplemental presence sensing devices used only in safeguard mode may cover all positions not covered by the main field.[^R0527]
- Supplemental sensing fields must prevent stroking or stop a stroke in process when interrupted.[^R0527]

### Stopping time and brake monitoring
- The press stopping time at 45, 60 and 90 degree crank positions must not exceed 125 percent of the top-of-stroke stopping time, using the heaviest upper die at the fastest speed.[^R0527]
- The brake monitor setting may allow an increase of no more than 10 percent of the longest top-of-stroke stopping time or 10 milliseconds, whichever is longer.[^R0527]

### Verification after die change
- After a die change, the safety distance, supplemental safeguarding and slide counterbalance adjustment must be checked by authorized persons.[^R0527]

# Equations
- Stopping time limit at 45, 60, 90 degrees: $t_{stop,\theta} \le 1.25\, t_{stop,TDC}$, where $t_{stop,\theta}$ is the stopping time at crank angle $\theta$ and $t_{stop,TDC}$ is the top-of-stroke stopping time (heaviest upper die, fastest speed).[^R0527]
- Brake monitor allowance: $\Delta t \le \max(0.10\, t_{stop,TDC,max},\ 10\ \text{ms})$, where $t_{stop,TDC,max}$ is the longest top-of-stroke stopping time.[^R0527]

# Practical guidance
- Provide a separate manual cycle initiation means for die setting.[^R0527]
- Check safety distance, supplemental safeguarding and slide counterbalance adjustment after every die change.[^R0527]
- Fix barriers to the press frame or bolster where personnel could pass through the sensing field undetected, or add supplemental presence sensing used only in safeguard mode.[^R0527]

# Related concepts

- [safety distance](/safety/safety-distance.md)
- [test rod](/testing_characterisation/test-rod.md)
- [presence-sensing device](/safety/presence-sensing-device.md)
- [brake monitor](/safety/brake-monitor.md)
- [stopping time](/safety/stopping-time.md)

[^R0527]: 29 CFR 1910.217 - Mechanical power presses (2024), p. 17, 18, 19, 20, 21, 24, 26
