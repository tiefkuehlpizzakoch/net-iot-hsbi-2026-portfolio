# Reflection 5

## Take-away
Every wireless tech is a trade-off: LoRa gets its huge range and ~155 dB link budget by giving up bandwidth, while ESP-NOW skips Wi-Fi handshake and routing overhead but stays limited by 2.4 GHz range and wall penetration.

## What went well / what was hard
Sending ESP-NOW frames and bridging them to MQTT worked well and was faster to get running than expected. Wrapping my head around how link budget gains and losses actually add up in dB took a bit of reading, and documenting everything cleanly alongside the screenshots took some time.

## Peers & Help
Worked with my pod on the greenhouse radio choices and testing the ESP-NOW frames and MQTT bridge.

## AI verification
Checked the link budget math and trade-offs against the course material, and verified ESP-NOW and the MQTT bridge directly on the boards.
