---
type: Model
title: DTLS
description: Datagram Transport Layer Security, a TLS variant for UDP that tolerates lost or out-of-order packets; it is heavy for constrained IoT devices and is being optimised, for example with 6LoWPAN header compression.
tags: []
sources:
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Datagram Transport Layer Security, a TLS variant for UDP that tolerates lost or out-of-order packets; it is heavy for constrained IoT devices and is being optimised, for example with 6LoWPAN header compression.

# Key facts

- DTLS was not originally designed for constrained IoT devices, so lightweight variants and 6LoWPAN header compression of DTLS headers are being developed.[^R0405]

# Related concepts

- [TLS](/process_design_simulation/tls.md)
- [CoAP](/process_design_simulation/coap.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 174
