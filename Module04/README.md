# Module 4 — MQTT, CoAP, HTTP & Decoupled Integration

## Learning Goals

<a id="lg1"></a>
### LG1 — MQTT

Deeply understand the MQTT protocol mechanisms: topic hierarchies, QoS levels, retained messages, and Last Will and Testament (LWT) — and place MQTT against CoAP and HTTP.

We addressed the HTTP baseline and its coupling limits in Task 1. Task 2 covers our MQTT topic design, Task 3 compares CoAP and MQTT, and the Study Log summarizes MQTT, CoAP, and HTTP. The practical QoS, retain, and LWT results are still missing.

**Evidence:** [Task 1](#task-1), [Task 2](#task-2), [Task 3](#task-3), [Study Log](#study-log)

<a id="lg2"></a>
### LG2 — Node-RED

Build data pipelines, state machines, and dashboards in **your own Node-RED** on the class host or your laptop.

We demonstrated the HTTP temperature dashboard in Task 1, according to our group notes. The command path and bridge flow referred to in Task 4 still need written documentation (screenshots linked in Task 4).

**Evidence:** [Task 1](#task-1) (dashboard), [Task 4](#task-4) (screenshots; bridge and command path notes pending)

<a id="lg3"></a>
### LG3 — Integration

Develop event-driven programmatic integration services in **Python using `paho-mqtt` and IoTknit** on a laptop, or in **MicroPython on the router** where the service fits.

We used a Python HTTP sender in Task 1 and an MQTT client in Task 2. This is a step towards event-driven MQTT integration, while the full IoTknit or router-side implementation is not yet documented.

**Evidence:** [Task 1](#task-1) (HTTP sender), [Task 2](#task-2) (MQTT script), [Task 4](#task-4) (integration evidence)

<a id="lg4"></a>
### LG4 — Decoupling

Experience the power of pub/sub abstraction by swapping simulated/mock devices with physical M5Stack nodes with zero downstream code changes.

We simulated a cooling unit in Task 1 and separated its MQTT topics in Task 2. These tasks address simulation and decoupling. We still need to document the physical M5Stack swap without downstream code changes.

**Evidence:** [Task 1](#task-1), [Task 2](#task-2), [Task 4](#task-4)

---

<a id="study-log"></a>
## Study Log — MQTT vs. CoAP vs. HTTP

**Proves:** [LG1](#lg1)

| Aspect | HTTP (Task 1) | MQTT (Task 2) | CoAP (Task 3) |
|---|---|---|---|
| **Transport** | TCP | TCP (via broker) | UDP (Port 5683, direct peer-to-peer) |
| **Architecture** | Request/Response (tightly coupled to URL & payload) | Publish/Subscribe (decoupled via central broker) | Request/Response (lightweight, no broker needed) |
| **Connection & Failure Detection** | Per-request error/timeout | Active broker connection status (`connected` / `connecting`) & LWT | Silent timeouts; no built-in connection status or LWT |
| **NAT / Traversal** | Needs reachable endpoint | Outbound connection to broker | Requires manual NAT port forwarding to reach device |

---

<a id="task-1"></a>
## Task 1 — HTTP Baseline & Coupling

**Proves:** [LG1](#lg1), [LG2](#lg2), [LG3](#lg3), [LG4](#lg4)

The sender knows three things that are really the reader's business:
- **The transport:** that the value travels as an HTTP POST to a specific URL, with `json={"temp": ...}`.
- **The address:** `ulno-oldplex04.hsbi01.ulno.mesh:18080/warehouse/temp`.
- **The payload shape:** the key is `temp`, the value is a float rounded to 2 decimals.

That's the coupling. The sender is *"a temperature source that happens to speak HTTP-POST-to-that-endpoint-with-that-JSON-key."* If any of those three change, the sender breaks — even though the physical fact it's reporting (*"it's ~20°C and drifting"*) hasn't changed.

**Code:** [http-solution.py](./http-solution.py)

---

<a id="task-2"></a>
## Task 2 — MQTT Topic Plan & Experiments

**Proves:** [LG1](#lg1), [LG3](#lg3), [LG4](#lg4)

### Topic Plan

Our tree consists of the following elements: `cold/ac/env`, `cold/ac/set`, `cold/ac/status`:

```text
cold/ac/env      ← state (telemetry): "it IS 21.3°C right now"
cold/ac/set      ← command: "make it 22.0°C"
cold/ac/status   ← state (presence): "device IS online/offline"
```

| Topic | Type | Direction | Retained? |
|---|---|---|---|
| `cold/ac/set` | Command | Dashboard → Device | **Yes** (device needs to know target after reboot) |
| `cold/ac/env` | State (measurement) | Device → Dashboard | **No** (stale in seconds) |
| `cold/ac/status` | State (presence) | Device → Dashboard | **Yes** (late subscribers need to know if online) |

### MQTT Experiments

**Code:** [mqtt-solution.py](./mqtt-solution.py)

The results when pressing `Ctrl+C`:

```text
  3.63 °C  power=on
  3.61 °C  power=on
  3.77 °C  power=on
  3.74 °C  power=on
  3.81 °C  power=on
  3.87 °C  power=on
  3.88 °C  power=on
  3.85 °C  power=on
  3.98 °C  power=on
  4.09 °C  power=on
  4.14 °C  power=on
  4.06 °C  power=on
  4.20 °C  power=on
  4.09 °C  power=on
  3.98 °C  power=on
^C1795788490.113 stop
```

---

<a id="task-3"></a>
## Task 3 — CoAP Server & UDP Comparison

**Proves:** [LG1](#lg1)

### CoAP Server

```python
import asyncio
import aiocoap
import aiocoap.resource as resource


class TempResource(resource.Resource):
    async def render_get(self, request):
        payload = b'{"temp": 21.5}'
        return aiocoap.Message(payload=payload)


async def main():
    root = resource.Site()
    root.add_resource(['temp'], TempResource())

    # Auf allen Interfaces (0.0.0.0) auf UDP-Port 5683 lauschen
    await aiocoap.Context.create_server_context(root, bind=('192.168.14.59', 5683))
    print("CoAP-Server läuft auf Port 5683 (/temp)...")
    await asyncio.get_running_loop().create_future()


if __name__ == "__main__":
    asyncio.run(main())
```

### Observations
- **Outage behavior (Q4):** When I interrupt the CoAP interface (e.g., by disabling the CoAP port), Node-RED does not actively notice the outage. The requests simply time out, and there is no connection status. When I interrupt the MQTT interface (e.g., by changing the port of the MQTT broker node), Node-RED detects the connection loss and changes the status from `connected` to `connecting`. In this case, CoAP still continues to deliver data because it communicates directly with the device and does not require a broker.
- **UDP trade-offs (Q5):** UDP bought lightweight, connectionless communication without needing a broker, but it cost manual NAT port forwarding to reach the device and resulted in silent timeouts instead of active connection status or Last Will messages.
- CoAP runs on **UDP port 5683**, and communication between two peers is simply sending UDP packets directly to each other's IP addresses.

---

<a id="task-4"></a>
## Task 4 — Integration & Screenshots

**Proves:** [LG1](#lg1), [LG2](#lg2), [LG3](#lg3), [LG4](#lg4)

- **HTTP solution:** [betterhttp.py](./betterhttp.py)
- **Screenshots:**
  - [Screenshot10.png](./pictures/Screenshot10.png)
  - [Screenshot11.png](./pictures/Screenshot11.png)
  - [Screenshot12.png](./pictures/Screenshot12.png)

---

## Reflection 4

[Reflection 5](../Reflections/ref05.md)
