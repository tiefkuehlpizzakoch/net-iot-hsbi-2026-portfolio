# Reflection 6

## Take-away
Modbus only puts raw bytes (function code + data) on the wire without any labels, so the slave device's register map decides what a value actually means. Also, Wi-Fi + MQTT is fine for logging data every few seconds, whereas hard real-time tasks like synchronizing axes need a deterministic protocol like EtherCAT.

## What went well / what was hard
Building the Modbus-to-MQTT bridge against the simulated meter and matching the right protocol to each job worked well. Keeping track of register addresses (the classic "off-by-one" problem) and the extra overhead like RTU CRC vs. TCP MBAP headers took a bit of attention.

## Peers & Help
Worked with my pod on the protocol comparison, determinism notes, and testing the Modbus bridge.

## AI verification
Checked the Modbus bridge output directly against the simulated meter and verified the protocol and framing details against the course material.
