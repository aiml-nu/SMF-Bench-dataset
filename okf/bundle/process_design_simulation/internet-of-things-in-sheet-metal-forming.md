---
type: Equipment
title: internet of things in sheet metal forming
description: Integration of networked sensors, RFID and cloud/fog computing into forming lines for monitoring and control, using application-layer protocols.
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

Integration of networked sensors, RFID and cloud/fog computing into forming lines for monitoring and control, using application-layer protocols.

# Key facts

- IoT in manufacturing uses unique identifiers to monitor and control integrated mechanical and electrical machines, and data can be sent over a LAN and accessed remotely.[^R0405]
- Fog computing brings processing closer to the network edge, reducing latency and communication bottlenecks when integrated with cloud and IoT.[^R0405]
- MQTT is the preferred protocol at the lowest IoT device level because it suits devices with limited resources, while REST HTTP is used at the fog layer.[^R0405]
- MQTT, AMQP and DDS use publish/subscribe; CoAP and REST HTTP use request/response; MQTT and AMQP provide three QoS levels while CoAP offers limited QoS.[^R0405]

# Related concepts

- [industry 4.0 in sheet metal forming](/economics_sustainability/industry-4-0-in-sheet-metal-forming.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 155, 156, 167, 169, 171, 172
