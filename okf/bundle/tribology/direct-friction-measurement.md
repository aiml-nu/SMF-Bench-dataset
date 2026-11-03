---
type: Operation
title: direct friction measurement
description: Measuring friction in a single experiment from the torque on a non-rotating tool pin, instead of differencing two separate test forces.
tags: []
sources:
- id: R0460
  resource: /references/R0460.md
  title: Bending Under Tension Test with Direct Friction Measurement
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Measuring friction in a single experiment from the torque on a non-rotating tool pin, instead of differencing two separate test forces.

# Key facts

- The traditional differential method estimates friction as the difference between front tensions of a fixed-pin test and a freely rotating-pin test, which gives scatter when conditions are non-steady.[^R0460]
- The direct method measures torque on the non-rotating pin with a piezoelectric torque transducer, so friction is obtained from one experiment, suited to non-steady conditions where interface temperature rises from frictional heat.[^R0460]
- Average friction stress is computed as tau = 2T/(pi w R^2), where T is the mean torque, w the strip width and R the die or effective bending radius.[^R0460]

# Equations

- $\tau = \frac{2T}{\pi w R^{2}}$ — average friction stress; T is torque on the tool pin, w strip width, R die radius or effective bending radius[^R0460]

# Related concepts

- [friction stress](/tribology/friction-stress.md)
- [bending under tension test](/testing_characterisation/tension-bending-test.md)
- [torque](/testing_characterisation/torque.md)
- [friction coefficient](/tribology/friction-coefficient.md)

[^R0460]: Bending Under Tension Test with Direct Friction Measurement (2006), p. 1, 2, 3
