---
type: Material
title: AMQP
description: Advanced Message Queuing Protocol, an open messaging standard using exchanges, queues and bindings within a broker, with TCP transport and three QoS levels.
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

Advanced Message Queuing Protocol, an open messaging standard using exchanges, queues and bindings within a broker, with TCP transport and three QoS levels.

# Key facts

- In AMQP 0.9.1, publishers send messages to an exchange, which routes them to one or more queues according to bindings; messages are duplicated when several subscribers need them.[^R0405]
- AMQP requires substantial processing power and memory, so it is considered heavy for IoT devices and better suited to systems without bandwidth or processing limits.[^R0405]

# Related concepts

- [publish-subscribe paradigm](/process_design_simulation/publish-subscribe-paradigm.md)
- [TLS](/process_design_simulation/tls.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 176
