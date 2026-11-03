---
type: Material
title: CoAP
description: Constrained Application Protocol for constrained devices, using request/response over UDP with optional confirmable messages and observe option for server-driven updates.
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

Constrained Application Protocol for constrained devices, using request/response over UDP with optional confirmable messages and observe option for server-driven updates.

# Key facts

- CoAP confirmable (CON) messages require an acknowledgement (ACK) from the recipient, while non-confirmable (NON) messages do not, and this choice provides a limited form of quality of service.[^R0405]
- Adding an observe option to a CoAP GET request lets a client receive ongoing updates from the server whenever the resource changes.[^R0405]
- Secure CoAP uses DTLS, a version of TLS modified to tolerate unreliable connections and packet loss, and its handshake includes a verification step that helps prevent denial-of-service attacks.[^R0405]
- CoAP header size is 4 bytes, and its latency is rated low in the comparison of IoT protocols.[^R0405]

# Related concepts

- [DTLS](/process_design_simulation/dtls.md)
- [publish-subscribe paradigm](/process_design_simulation/publish-subscribe-paradigm.md)
- [MQTT](/process_design_simulation/mqtt.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 174, 177
