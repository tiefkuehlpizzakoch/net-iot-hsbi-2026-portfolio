# Reflection 3

## Take-away
An overlay network like Nebula lets you reach devices behind campus firewalls or CGNAT without opening any inbound ports. The lighthouse mostly just acts as an address book and only relays traffic if direct hole punching fails.

## What went well / what was hard
Installing the Nebula bundle and `luci-proto-nebula` on the router worked fine, and reaching our Node-RED instance on the Optiplex cluster over `10.100.0.19` was pretty smooth. With `iperf3` I first got `Connection refused` because I tried running the server and client in the same terminal window. Also the overlay throughput (~3-4 Mbit/s) was noticeably slower than local speeds.

## Peers & Help
Kelvin from another group pointed out that `iperf3 -s` has to run in a separate terminal window, which fixed the test right away.

## AI verification
Verified the Nebula setup and throughput directly on the router using `ping`, `iperf3` against `10.100.1.1`, and by opening the Node-RED UI in the browser.
