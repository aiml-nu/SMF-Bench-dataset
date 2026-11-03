---
type: Model
title: publish-subscribe paradigm
description: Messaging model in which publishers send messages to topics or exchanges and subscribers receive them via a broker or peer-to-peer link, decoupling senders from receivers.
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

Messaging model in which publishers send messages to topics or exchanges and subscribers receive them via a broker or peer-to-peer link, decoupling senders from receivers.

# Key facts

- In publish-subscribe, a server or broker informs subscribed clients of changes instead of clients repeatedly polling for updates, which reduces unnecessary traffic for monitoring asset status.[^R0405]
- DDS uses a publish-subscribe architecture without a broker, so publishers can post content even when no subscribers are interested, and removing the broker lowers the risk of total system failure.[^R0405]

# Related concepts

- [MQTT](/process_design_simulation/mqtt.md)
- [DDS](/process_design_simulation/dds.md)
- [CoAP](/process_design_simulation/coap.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 174, 175
