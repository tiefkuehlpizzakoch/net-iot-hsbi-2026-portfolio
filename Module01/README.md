# Module 1 — IoT Introduction, MQTT, Node-RED & OSI vs. TCP/IP

## Learning Goals

<a id="lg1"></a>
### LG1 — Introduction

> Explain how this class works — learning goals as the contract, negotiable tasks, evidence in a portfolio — and start your own portfolio with a note on what you already know, what you expect, and who your pod is.

I worked in collaboration with Maxim Sukhonosov. In this class the focus is fully on learning the basics of networking, getting to know the OSI model, and putting that knowledge into practice using microcontrollers provided by our teacher. We are graded based upon how well we understood the subject, which we have to prove by completing the course tasks and using the learning goals. More about me in the [Who am I?](#who-am-i) section.

**Evidence:** [Who am I?](#who-am-i), [Task 1](#task-1)

<a id="lg2"></a>
### LG2 — MQTT

> Explain publish/subscribe with an MQTT broker: the star topology, hierarchical topics, wildcards, and why decoupling producers from consumers is what makes an IoT system maintainable.

In MQTT's publish/subscribe model, devices never talk directly to each other but connect to a central broker in a star topology. Messages are published to hierarchical topics, allowing subscribers to use wildcards (like `+` or `#`) to easily filter and receive data from multiple sources. This setup completely decouples producers from consumers, making the IoT system highly maintainable since devices can be added or replaced without reconfiguring the rest of the network.

**Evidence:** [Task 4](#task-4), [Task 5](#task-5), [Task 7](#task-7)

<a id="lg3"></a>
### LG3 — Node-RED

> Build Node-RED flows that subscribe and publish, turn a physical button into a remote actuator action, and render live telemetry as a gauge, a chart, and a wildcard aggregation.

Answered in Tasks 3–7.

**Evidence:** [Task 3](#task-3), [Task 4](#task-4), [Task 5](#task-5), [Task 6](#task-6), [Task 7](#task-7)

<a id="lg4"></a>
### LG4 — 1-Wire & OTA

> Wire a digital 1-wire sensor, read its value over MQTT, and explain the declarative OTA loop (one line in `setup.cpp` → a fleet-wide deployment) and what it changes for a real fleet.

Answered in Tasks 6–7.

**Evidence:** [Task 6](#task-6), [Task 7](#task-7)

<a id="lg5"></a>
### LG5 — OSI vs. TCP/IP

> Critically analyze the ISO/OSI 7-layer model against real TCP/IP in IoT systems (referencing RFC 3439 and RFC 1958), and quantify header overhead from a capture taken at the edge — the router, an ESP32 tap, or a provided dump — stating every assumption.

Completed in Tasks 1–2. There we discussed the OSI model and why the TCP/IP 4-layer model is preferred over the 7-layer model, especially in everyday use.

**Evidence:** [Task 1](#task-1), [Task 2](#task-2)

<a id="lg6"></a>
### LG6 — System Story

> Craft a system story that is concrete enough to pitch, spanning the computing continuum with named stakeholders, devices, and interfaces — and name the weakest link in it.

Answered in Task 10.

**Evidence:** [Task 10](#task-10)

---

<a id="who-am-i"></a>
## Who am I?

**Proves:** [LG1](#lg1)

- **Programming experience:** Python, Java, C(++)
- **No prior experience with:** microcontrollers, configuring a router, Wireshark
- **Prior experience with:** MQTT, command line, Git / GitHub
- **Goal & expectations:** I'd like to connect sensors like moisture sensors with a dashboard and get the hands-on experience I need for my own home automation projects.

---

## Study Log

<a id="task-1"></a>
### Task 1
**Proves:** [LG1](#lg1), [LG5](#lg5)

Shared pod portfolio reference: [Maxim's Module 1 README](https://github.com/Rein2Max/iot-test/blob/main/Module01/README.md)

<a id="task-2"></a>
### Task 2
**Proves:** [LG5](#lg5)

Based on our discussions, the TCP/IP model simplifies the OSI model by aggregating Session, Presentation, and Application Layers into **one** common Application Layer, while Data Link and Physical Layers belong to the Network Access Layer.

<a id="task-3"></a>
### Task 3
**Proves:** [LG3](#lg3)

Screenshot is in: [./pictures/](./pictures/)

<a id="task-4"></a>
### Task 4
**Proves:** [LG2](#lg2), [LG3](#lg3)

The button and LED are on the same board, but the signal took a round trip through the network because the firmware publishes the button press to the broker and subscribes to a separate topic for the LED — so the board talks to the broker, not directly to itself.

<a id="task-5"></a>
### Task 5
**Proves:** [LG2](#lg2), [LG3](#lg3)

It allows for asynchronous communication and decouples message producers from consumers, enhancing scalability and flexibility in distributed systems. Its single point of failure typically lies in the message broker, which can disrupt message delivery if it fails; to mitigate this, implementing redundancy or failover mechanisms for the broker would be beneficial.

<a id="task-6"></a>
### Task 6
**Proves:** [LG3](#lg3), [LG4](#lg4)

The cable is needless because the data was transferred to the stick, allowing the stick to work with the data afterwards.

<a id="task-7"></a>
### Task 7
**Proves:** [LG2](#lg2), [LG3](#lg3), [LG4](#lg4)

If each pod had invented its own topic names, `+/temp` would break, making it impossible to aggregate all sensor data from the room into a single, unified chart or heatmap.

<a id="task-10"></a>
### Task 10
**Proves:** [LG6](#lg6)

- **Person:** Malik Yilmaz, field engineer, 7:15 a.m., walking into a district-heating substation.
- **Stake:** He can't tell whether the temperature reading is real or a dead sensor — and a burst pipe at −127 °C would look the same on the dashboard.
- **Continuum:** M5StickC (DS18B20 on GPIO32) —Wi-Fi 802.11→ classroom AP —IPv4/TCP→ Mosquitto broker at `192.168.114.1:1883` —MQTT→ Node-RED container —WebSocket→ browser gauge + `+/temp` chart.
- **Weakest link:** The broker (or the laptop running Node-RED). If the broker dies, the dashboard keeps showing the last value with no warning — it lies. **Fix:** Last Will + a stale-data indicator (Module 4).
- **One sentence:** *"A basement sensor can tell the control room it's overheating without sending the reading through the internet — and the dashboard should say 'I don't know' when the link drops, not show yesterday's number."*

---

## Reflection 1

[Reflection 1](../Reflections/ref01.md)
