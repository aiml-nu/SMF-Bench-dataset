---
type: Material
title: XMPP
description: Extensible Messaging and Presence Protocol, an XML-based text protocol for messaging and presence that uses TCP.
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

Extensible Messaging and Presence Protocol, an XML-based text protocol for messaging and presence that uses TCP.

# Key facts

- XMPP is text-based and uses XML, so its messages are large and unsuitable for links with limited bandwidth, and it lacks guaranteed QoS.[^R0405]
- XMPP specifies TLS for confidentiality and integrity, unlike MQTT and CoAP where encryption is not part of the specification.[^R0405]

# Related concepts

- [TLS](/process_design_simulation/tls.md)
- [publish-subscribe paradigm](/process_design_simulation/publish-subscribe-paradigm.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 176
