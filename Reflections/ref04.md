# Reflection 4

## Take-away
HTTP tightly couples the sender to a specific URL, transport, and JSON key, whereas MQTT decouples devices through a broker and clear topic splits (`env`, `set`, `status`). CoAP over UDP (port 5683) is lightweight and works without a broker, but fails silently on timeouts instead of showing a connection status like MQTT. On the organizational side, noting down key addresses, links, and paths right at the start saves a lot of unnecessary debugging time.

## What went well / what was hard
Setting up the Python HTTP sender, the MQTT topic plan, and the `aiocoap` server worked well, and cutting the CoAP vs. MQTT port made the difference between both protocols very clear. Two small organizational issues slowed us down: the project path in VS Code was set wrong at first, and we forgot our Node-RED link and didn't adjust it properly right away after getting it again.

## Peers & Help
Worked with my pod on the HTTP dashboard, the topic hierarchy, and testing the protocol outage behavior in Node-RED. Kelvin Franke helped us out by sharing the Node-RED link when we couldn't find it.

## AI verification
Checked the Python scripts (`http-solution.py`, `mqtt-solution.py`, and the `aiocoap` server) by running them live against Node-RED and deliberately breaking the CoAP and MQTT ports to see the actual behavior.
