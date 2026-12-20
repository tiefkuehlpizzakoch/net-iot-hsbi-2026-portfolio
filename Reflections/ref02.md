# Reflection 2

## Take-away
Don't flash the transition firmware twice, it breaks the router config. Running `tcpdump` directly on the router is much easier than doing it on a laptop.

## What went well / what was hard
Getting OpenWrt and the USB storage running on the Cudy router worked well in the end, both on eduroam and at home. Changing the LAN subnet to `192.168.14.1/26` and fixing the double-flash mistake took some time. Also OpenWrt uses `apk` now instead of `opkg` and `ss` wasn't installed.

## Peers & Help
Worked together with Maxim Sukhonosov and Shuofeng Liu on the router setup and subnetting. Kelvin Franke also helped us out when we got stuck.

## AI verification
Checked commands directly on the router via SSH (`ip addr show`, `df -h`) and with `tcpdump`.
