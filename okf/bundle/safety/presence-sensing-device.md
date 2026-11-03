---
type: Equipment
title: presence-sensing device
description: A safeguard that detects body parts in a sensing field and sends a stop signal to prevent or halt machine operation.
tags:
- safeguarding
- light curtain
- safety mat
- presence sensing
- point of operation
- press safety
aliases:
- presence sensing device
sources:
- id: R0522
  resource: /references/R0522.md
  title: 'Current Intelligence Bulletin 49: Injuries and Amputations Resulting from Work with Mechanical Power Presses'
- id: R0524
  resource: /references/R0524.md
  title: Safeguarding Equipment and Protecting Employees from Amputations (OSHA 3170-02R)
- id: R0527
  resource: /references/R0527.md
  title: 29 CFR 1910.217 - Mechanical power presses
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
A presence-sensing device is a safeguard that sends a stop signal when its sensing field is penetrated or disturbed. Common types include photoelectric, radio-frequency (capacitance) and electromagnetic devices, as well as light curtains and safety mats. It interlocks with machine controls to stop or prevent machine motion when a body part enters the danger zone.[^R0524][^R0527][^R0522]

# Key facts

### Operation and interlock
- Presence-sensing devices use photoelectric, radio frequency or electromagnetic fields and stop the machine when the field is disturbed.[^R0524]
- Light curtains, radio-frequency devices or safety mats can stop machine operation when any part of an employee's body is detected in the sensing field, when properly applied.[^R0524]
- The device must be interlocked into the control circuit so that slide motion is prevented or stopped if a hand or body part is in the sensing field during the downstroke.[^R0527]
- Muting of the protective function during the upstroke is allowed for parts ejection, circuit checking and feeding.[^R0527]
- Devices must be maintained and aligned so the sensing field effectively guards the point of operation.[^R0522]

### Machine applicability
- Presence-sensing devices cannot be used on full-revolution clutch presses because the cycle cannot be interrupted once started; they suit part-revolution or hydraulic presses.[^R0524]
- The notes disagree on scope: some state they are used on part-revolution clutch presses, while others say they may not be used on full-revolution clutch machines; both statements are consistent with the restriction on full-revolution machines.[^R0522][^R0527][^R0524]
- A light curtain may be used on hydraulic shears or part-revolution shears to protect operators.[^R0524]
- Presence-sensing devices and two-hand controls are listed as primary safeguards for milling machine point-of-operation hazards.[^R0524]

### Sensitivity and blanking
- Light curtains used for presence-sensing initiation must have minimum object sensitivity not exceeding 1.25 inches (31.75 mm).[^R0527]
- Blanking of the sensing field is not permitted in presence-sensing initiation mode.[^R0527]
- Blanked-out light curtain channels leave openings unprotected and expose operators to point of operation hazards.[^R0524]

### Location
- In presence-sensing initiation mode, the device location must give at least the minimum safety distance for every tooling setup used on the press, or be adjusted at each tool change with a special tool.[^R0527]

# Equations
- Minimum object sensitivity limit: $d \le 1.25\ \text{in} = 31.75\ \text{mm}$, where $d$ is the minimum object sensitivity of the light curtain.[^R0527]

# Practical guidance
- Select presence-sensing devices only for part-revolution or hydraulic machines, not full-revolution clutch presses.[^R0524][^R0527]
- Keep the sensing field unblanked and aligned to guard the point of operation.[^R0524][^R0527][^R0522]
- Position the device to meet the minimum safety distance for every tooling setup, or readjust it at each tool change.[^R0527]

# Related concepts

- [part revolution clutch](/safety/part-revolution-clutch.md)
- [point of operation](/safety/point-of-operation.md)
- [safeguarding device](/safety/safeguarding-device.md)
- [full revolution clutch](/safety/full-revolution-clutch.md)
- [point of operation guard](/safety/point-of-operation-guard.md)
- [amputation](/safety/amputation.md)
- [light curtain](/safety/light-curtain.md)
- [press brake](/tooling_equipment/press-brake.md)
- [point of operation guarding](/safety/point-of-operation-guarding.md)
- [safety distance](/safety/safety-distance.md)
- [presence sensing device initiation](/safety/presence-sensing-device-initiation.md)
- [stopping time](/safety/stopping-time.md)

[^R0522]: Current Intelligence Bulletin 49: Injuries and Amputations Resulting from Work with Mechanical Power Presses (1987), p. 7, 17, 18
[^R0524]: Safeguarding Equipment and Protecting Employees from Amputations (OSHA 3170-02R) (2007), p. 16, 23, 27, 36, 46, 49
[^R0527]: 29 CFR 1910.217 - Mechanical power presses (2024), p. 9, 22, 23
