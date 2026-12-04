<a id="lg1"></a>

### LG1 — MQTT

Deeply understand the MQTT protocol mechanisms: topic hierarchies, QoS levels, retained messages, and Last Will and Testament (LWT) — and place MQTT against CoAP and HTTP.

We addressed the HTTP baseline and its coupling limits in Task 1. Task 2 covers our MQTT topic design, and the Study log compares MQTT, CoAP and HTTP. The practical QoS, retain and LWT results are still missing.

**Evidence:** [Task 1](#task-1), [Task 2](#task-2), [Study log](#study-log).

<a id="lg2"></a>

### LG2 — Node-RED

Build data pipelines, state machines, and dashboards in **your own Node-RED** on the class host or your laptop.

We demonstrated the HTTP temperature dashboard in Task 1, according to our group notes. The command path and bridge flow referred to in Task 4 still need evidence.

**Evidence:** [Task 1](#task-1) (dashboard), [Task 4](#task-4) (bridge and command path not yet documented).

<a id="lg3"></a>

### LG3 — Integration

Develop event-driven programmatic integration services in **Python using `paho-mqtt` and IoTknit** on a laptop, or in **MicroPython on the router** where the service fits.

We used a Python HTTP sender in Task 1 and discussed the Python environment during the MQTT work in Task 2. This is a step towards event-driven MQTT integration, but the working MQTT service and IoTknit or router-side implementation are not yet documented.

**Evidence:** [Task 1](#task-1) (HTTP sender), [Task 2](#task-2) (environment setup), [Task 4](#task-4) (integration evidence pending).

<a id="lg4"></a>

### LG4 — Decoupling

Experience the power of pub/sub abstraction by swapping simulated/mock devices with physical M5Stack nodes with zero downstream code changes.

We simulated a cooling unit in Task 1 and separated its MQTT topics in Task 2. These tasks address simulation and decoupling. We still need to demonstrate the publisher swap, especially the physical M5Stack swap without downstream code changes.

**Evidence:** [Task 1](#task-1), [Task 2](#task-2), [Task 4](#task-4) (swap evidence pending).

# Task 1

> The sender knows three things that are really the reader's business:

> The transport — that the value travels as an HTTP POST to a specific URL, with json={"temp": ...}.
> The address — ulno-oldplex04.hsbi01.ulno.mesh:18080/warehouse/temp.
> The payload shape — the key is temp, the value is a float rounded to 2 decimals.

> That's the coupling. The sender is "a temperature source that happens to speak HTTP-POST-to-that-endpoint-with-that-JSON-key." If any of those three change, the sender breaks — even though the physical fact it's reporting ("it's ~20°C and drifting") hasn't changed.

<a href="lg1">This proves LG1</a> and <a href="lg2">LG2</a>
<a href="./http-solution.py">HTTP Solution is here:</a>

# Task 2
## Topic plan
> Our tree consists of the following elements: cold/ac/env, cold/ac/set, cold/ac/status
> The tree is something like this:
cold/ac/env      ← state (telemetry): "it IS 21.3°C right now"
cold/ac/set      ← command: "make it 22.0°C"
cold/ac/status   ← state (presence): "device IS online/offline"

> The split looks something like this:
cold/ac/set	Command	Dashboard → device	Yes (device needs to know target after reboot)
cold/ac/env	State (measurement)	Device → dashboard	No (stale in seconds)
cold/ac/status	State (presence)	Device → dashboard	Yes (late subscribers need to know if online)
## MQTT experiments

<a href ="./mqtt-solution.py">MQTT Solution is here</a>

> The results when pressing Ctrl+C:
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

<a href="lg1">This proves LG1</a>

# Task 3

>CoAP Server:
>import asyncio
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
    print("CoAP-Server lÃ¤uft auf Port 5683 (/temp)...")
    await asyncio.get_running_loop().create_future()

if __name__ == "__main__":
    asyncio.run(main())
> 4. When I interrupt the CoAP interface (e.g., by disabling the CoAP port), Node-RED does not actively notice the outage. The requests simply time out, and there is no connection status. When I interrupt the MQTT interface (e.g., by changing the port of the MQTT broker node), Node-RED detects the connection loss and changes the status from connected to connecting. In this case, CoAP still continues to deliver data because it communicates directly with the device and does not require a broker.

> 5. UDP bought lightweight, connectionless communication without needing a broker, but it cost manual NAT port forwarding to reach the device and resulted in silent timeouts instead of active connection status or Last Will messages.

< CoAP runs on UDP port 5683, and communication between two peers is simply sending UDP packets directly to each other's IP addresses.

<a href="lg1">This proves LG1</a>

# Task 4

> Link to the HTTP solution: <a href ="./betterhttp.py">here</a>
> Screenshots that prove the Tasks and the Learning goals can be found here:
<a href="./pictures/Screenshot10.png"></a>
<a href="./pictures/Screenshot11.png"></a>
<a href="./pictures/Screenshot12.png"></a>

> And thus this proves all the learning goals:
<a href="lg1">LG1</a>
<a href="lg2">LG2</a>
<a href="lg3">LG3</a>
<a href="lg4">LG4</a> 
