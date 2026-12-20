# Module 6 — Fieldbus Protocols, Determinism & Modbus

## Learning Goals

<a id="lg1"></a>
### LG1 — Fieldbus Protocols & Layers

> Place fieldbus protocols (Modbus RTU/TCP, OPC-UA, CAN, EtherCAT, TSN) on the layers and justify one choice per job.

**Evidence:** [Task 1](#task-1)

<a id="lg2"></a>
### LG2 — Determinism

> Explain determinism: why a motion-control loop cannot run over ordinary Wi-Fi/TCP, and what EtherCAT and TSN change.

**Evidence:** [Task 2](#task-2)

<a id="lg3"></a>
### LG3 — Protocol Wrapper & Register Maps

> Explain the wrapper as three translations — register → named field, polling → publish, device → topic — and say what it loses.

**Evidence:** [Task 3](#task-3)

<a id="lg4"></a>
### LG4 — Modbus → MQTT Bridge

> Build a Modbus → MQTT bridge against a simulated meter.

**Evidence:** [Task 1](#task-1), [./pictures1000/](./pictures1000/)

---

<a id="task-1"></a>
## Task 1 — Protocol Selection & Modbus → MQTT Bridge

**Proves:** [LG1](#lg1), [LG4](#lg4)

| Job | Requirement | Chosen Stack | Justification |
|---|---|---|---|
| **Job 1** | Log temperature and power every 5 s for a dashboard | **Wi-Fi + MQTT** | Saves resources and fits non-real-time telemetry |
| **Job 2** | Emergency-stop a blade and keep two conveyor axes in step | **EtherCAT** | Provides hard real-time capabilities to synchronize axes |

**Bridge evidence:** Screenshots in [./pictures1000/](./pictures1000/).

---

<a id="task-2"></a>
## Task 2 — Determinism (Wi-Fi/TCP vs. EtherCAT & TSN)

**Proves:** [LG2](#lg2)

Proof in [./pictures1000/](./pictures1000/).

---

<a id="task-3"></a>
## Task 3 — Raw Modbus PDU & Register Meaning

**Proves:** [LG3](#lg3)

### What actually travels on the wire
The raw binary PDU itself consists of a **function code + data**, with no "meaning" attached. What travels on the wire is only a sequence of bytes — `03` means *"read holding registers,"* but the byte itself doesn't carry the label `"temperature"` or `"power"`. That meaning is an agreement between the two devices' register maps, and it never appears in the video's animation or on the wire.

Additionally, there are the silent **CRC check bits for RTU** (2 bytes) or the **MBAP header for TCP** (7 bytes: transaction ID, protocol ID, length, unit ID) — diagrams typically draw *"address / function / data"*, but the actual wire also carries error-checking or transport-wrapper overhead.

### Who decides the meaning of a bit — the device or the reader?
The **slave device** (and its documentation/manual) decides, not the Modbus protocol. Modbus defines four data tables (coils, discrete inputs, input registers, holding registers), but which register address stores temperature and which stores power is entirely up to the device manufacturer's register map. The reader (master) only knows *"I'm reading holding register 40001"*; whether that 16-bit value means °C or kW depends on what the slave device says in its documentation. This is precisely the source of the common Modbus pitfall *"reading one register off."*

---

## Reflection 6

[Reflection 7](../Reflections/ref06.md)
