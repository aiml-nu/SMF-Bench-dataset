---
type: Equation
title: safety distance
description: Minimum distance between the point of operation and a palm button, presence sensing field or two-hand control, set from a hand-speed constant and press stopping or hazard time so the hand cannot reach the danger zone before the slide stops.
tags:
- safety distance
- hand speed
- presence sensing
- palm buttons
- two-hand control
- press stopping time
sources:
- id: R0522
  resource: /references/R0522.md
  title: 'Current Intelligence Bulletin 49: Injuries and Amputations Resulting from Work with Mechanical Power Presses'
- id: R0527
  resource: /references/R0527.md
  title: 29 CFR 1910.217 - Mechanical power presses
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Safety distance is the minimum separation between the point of operation and a safeguarding device such as dual palm buttons, a presence sensing device field, or a two-hand control. It is calculated from a hand-speed constant multiplied by the hazard or press stopping time, so the operator's hand cannot reach the die danger zone before the slide stops. [^R0522][^R0527]

# Key facts

### Verification and records
- The safety distance must be checked at the beginning of each shift and whenever a die change is made. [^R0527]
- The safety distance must be checked for each die used and at each new die set-up. [^R0522]
- The minimum safety distance (D) must be shown on the label affixed to the press after installation and recertification. [^R0527]
- Safety distance calculations and stopping time measurements must be kept in the employer's records for each safety-system press. [^R0527]

### Presence sensing devices and two-hand controls
- For a presence sensing device the safety distance must be greater than 63 in/s multiplied by the press stopping time measured at about 90 degrees of crankshaft rotation; 63 in/s is the hand speed constant. [^R0527]
- For presence sensing device initiation, the safety distance adds penetration depth and control and brake monitor response terms, must be at least the calculated minimum, and uses the longest stopping time taken from averages at 45, 60 and 90 degree crank positions. [^R0527][^R0527]
- For two-hand trip devices the time T is the maximum time from tripping to die closure, equal to one and one-half crankshaft revolutions for a single engaging point full revolution clutch press. [^R0527]

### Palm buttons
- OSHA 1910.217(c)(3)(vii)(c) requires a minimum safety distance from the point of operation to dual palm buttons using a hand-speed constant of 1.6 m/s (63 in./s). [^R0522]
- NIOSH data suggest a single hand-speed constant may be inappropriate: it leads to long distances that make palm buttons impractical, and buttons may be too close when operators exceed the constant. [^R0522][^R0522]

# Equations
- $D = 1.6\,\mathrm{m/s} \times T$, where $D$ is the minimum safety distance from point of operation to palm button (m), $1.6$ m/s is the hand-speed constant, and $T$ is the hazard time (s); equivalently $D = 63$ in./s $\times T$. [^R0522]
- $D_s = 63\,\text{in/s} \times T_s$, where $D_s$ is the minimum safety distance for presence sensing devices and two-hand controls (in) and $T_s$ is the press stopping time (s). [^R0527][^R0527]
- $D_s = H \times (T_s + T_c + T_r + 2T_b) + D_{pf}$, where $H$ is hand speed (63 in/s), $T_s$ is the longest stopping time, $T_c$ is the sensing device response time, $T_r$ is the interposing element response time, $T_b$ is the allowed brake monitor time increase, and $D_{pf}$ is the penetration depth factor. [^R0527][^R0527]

# Practical guidance
- Check the safety distance at the start of each shift, at each die change, and for each die used. [^R0527][^R0522]
- Post the calculated minimum safety distance on the press label after installation and recertification, and keep the calculations and stopping time measurements in employer records. [^R0527][^R0527]

# Related concepts

- [stopping time](/safety/stopping-time.md)
- [hazard time](/safety/hazard-time.md)
- [hand speed](/safety/hand-speed.md)
- [dual palm-button control](/tooling_equipment/dual-palm-button-control.md)
- [presence sensing device initiation](/safety/presence-sensing-device-initiation.md)
- [test rod](/testing_characterisation/test-rod.md)
- [point of operation guard](/safety/point-of-operation-guard.md)
- [presence-sensing device](/safety/presence-sensing-device.md)
- [two hand control](/safety/two-hand-control.md)

[^R0522]: Current Intelligence Bulletin 49: Injuries and Amputations Resulting from Work with Mechanical Power Presses (1987), p. 6, 11, 14
[^R0527]: 29 CFR 1910.217 - Mechanical power presses (2024), p. 9, 10, 11, 22, 23, 25, 26
