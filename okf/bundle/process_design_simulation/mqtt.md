---
type: Material
title: MQTT
description: Lightweight publish-subscribe messaging protocol for constrained devices and unreliable networks, running over TCP, with clients connecting through a broker that routes messages by topic.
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

Lightweight publish-subscribe messaging protocol for constrained devices and unreliable networks, running over TCP, with clients connecting through a broker that routes messages by topic.

# Key facts

- MQTT has a minimal message header, so it uses significantly less energy than protocols such as HTTP, which is why it is often suggested for IoT communication.[^R0405]
- MQTT provides no encryption; data is sent in plain text, so TLS must be added as a separate layer, which adds overhead.[^R0405]
- MQTT-SN runs over UDP and replaces long topic names with numeric topic identifiers, reducing payload size, but it has few platform implementations.[^R0405]
- Authentication in MQTT is handled by brokers through the CONNECT packet, where the client declares a user name and password before the broker accepts or rejects the connection.[^R0405]

# Related concepts

- [publish-subscribe paradigm](/process_design_simulation/publish-subscribe-paradigm.md)
- [TLS](/process_design_simulation/tls.md)
- [CoAP](/process_design_simulation/coap.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 174, 175
