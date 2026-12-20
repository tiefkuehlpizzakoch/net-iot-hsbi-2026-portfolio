# Module 3 — Nebula and OpenWRT Setup (Overlay and Mesh Networks)

> **Name:** Julius Zünkeler

## Learning Goals

<a id="lg1"></a>
### LG1 — Explain overlay networks and when they beat a port forward

> By the end of this module, you can explain what an overlay network is and when it beats a port forward: changing WAN addresses, campus firewalls, CGNAT/DS-Lite, and hole punching. (The NAT variants are optional depth — you should know the shape of the problem even if you don't memorize the details.)

**Evidence:**
- [Task 4](#task-4): underlay vs. overlay explanation, the note to Mara
- [Task 5](#task-5): measurement discussion (where the path stops being a LAN)
- [Study Log](#study-log): CGNAT/DS-Lite note

<a id="lg2"></a>
### LG2 — Deploy a Nebula node from a bundle and explain each part

> By the end of this module, you can deploy a Nebula node from a bundle on the router, and explain what the CA, the certificate, the key, and the config each do.

**Evidence:**
- [Task 1](#task-1): bundle received, installed via SSH, `luci-proto-nebula` installed, `nebula1` up with its mesh address, lighthouse reachable, plus bundle component notes (no key material)
- [Task 4](#task-4): answer to *"Which file in the bundle is the credential, and what happens if it leaks?"*

<a id="lg3"></a>
### LG3 — Draw a network architecture involving an overlay and explain the mesh roles

> By the end of this module, you can draw a network architecture involving an overlay network and explain the network and the roles in the mesh (nodes, certificate, peer, lighthouse).

**Evidence:**
- [Overlay Plan](#overlay-plan): underlay/overlay sketches ([Pathway.png](./pictures/Pathway.png) and [Overlay.png](./pictures/Overlay.png)) with OSI labels, overlay addresses, lighthouse, Node-RED host, and MQTT path
- [Task 4](#task-4): three-sentence explanation (overlay, lighthouse/relay role, instructor setup)

<a id="lg4"></a>
### LG4 — Make the router the pod's gateway and move one MQTT message each way

> By the end of this module, you can make the router the pod's gateway into the overlay, reach your Node-RED instance on the Optiplex cluster through the overlay, and move one MQTT message each way.

**Evidence:**
- [Task 2](#task-2): Node-RED reachable through the overlay and screenshots in [./pictures/](./pictures/)

---

<a id="overlay-plan"></a>
## Overlay Plan

**Proves:** [LG3](#lg3)

The underlay/overlay architecture, OSI layer labels, and MQTT path are documented in the diagrams in `./pictures/`:

- **Pathway diagram:** [./pictures/Pathway.png](./pictures/Pathway.png)
- **Overlay architecture:** [./pictures/Overlay.png](./pictures/Overlay.png)

**Key mesh & LAN addresses:**
- **Pod LAN gateway (router):** `192.168.14.1/26`
- **Router Nebula overlay node (`nebula1`):** `10.100.0.19`
- **Overlay target / lighthouse:** `10.100.1.1`
- **Node-RED instance (Optiplex cluster):** `http://ulno-oldplex04.hsbi01.ulno.mesh:18080`

---

<a id="study-log"></a>
## Study Log

**Proves:** [LG1](#lg1)

### Nebula vs. Tailscale/Headscale & NetBird
Tailscale/Headscale and NetBird give you a managed or self-hosted control plane with automatic key distribution, identity-provider login, and built-in relay fallback, which Nebula leaves you to manage through manual certificate signing and lighthouse configuration. They also offer smoother cross-platform onboarding and zero-configuration NAT traversal out of the box, whereas Nebula requires you to understand and operate the CA, certificates, and static host maps yourself. This class runs its own CA instead because Nebula's trust model starts with the certificate authority: whoever holds the CA key controls every host's identity, and signing, distributing, and revoking certificates by hand is the point—it teaches you how the overlay's trust actually works before you can appreciate what the managed tools automate.

### CGNAT & DS-Lite
- **CGNAT (Carrier-Grade NAT):** ISP-level NAT putting many customers behind one shared public IPv4 address.
- **DS-Lite:** A variant that tunnels IPv4 over an IPv6-only ISP network to a central CGNAT gateway.
- **Impact on overlays:** Home routers are predictable enough for direct P2P hole punching; CGNAT/DS-Lite aren't, so traffic falls back to a relay.

---

<a id="task-1"></a>
## Task 1 — Nebula Bundle Deployment

**Proves:** [LG2](#lg2)

The bundle packages were received and installed on the router's storage via SSH, as well as `luci-proto-nebula`. The `nebula1` interface is up with its mesh address (`10.100.0.19`) and the lighthouse is reachable (screenshots in [./pictures/](./pictures/)).

### Bundle Notes (no key material)
- **CA (`ca.crt`):** The root trust anchor for the mesh. Every node uses it to verify whether another peer's certificate was legitimately signed by the class CA.
- **Host Certificate (`host.crt`):** The node's public identity card, signed by the CA. It binds the node's public key to its assigned overlay IP, name, and security groups.
- **Private Key (`host.key`):** The secret cryptographic key matching the host certificate, used to prove identity during the handshake and establish encrypted tunnels.
- **Config (`config.yml`):** Defines how the node operates—pointers to the CA/cert/key, the static host map for the lighthouse, punchy/relay settings, and firewall rules.

---

<a id="task-2"></a>
## Task 2 — Pod Gateway & Node-RED via Overlay

**Proves:** [LG4](#lg4)

Successfully connected through the pod LAN gateway to our Node-RED instance on the Optiplex cluster:
- **URL:** [http://ulno-oldplex04.hsbi01.ulno.mesh:18080](http://ulno-oldplex04.hsbi01.ulno.mesh:18080)
- **Evidence:** Screenshots in [./pictures/](./pictures/)

---

<a id="task-4"></a>
## Task 4 — Overlay Explanation, Note to Mara & Bundle Security

**Proves:** [LG1](#lg1), [LG2](#lg2), [LG3](#lg3)

### Three-Sentence Explanation (Overlay, Lighthouse & Setup)
An overlay is a virtual encrypted network on top of the normal internet, where machines use private addresses and talk as if they were on the same LAN. The lighthouse is just an address book: it tells peers where to find each other, and only passes traffic through itself when two peers cannot connect directly (for example, one is behind NAT or CGNAT). The instructor set up a public lighthouse, a CA, and one certificate per machine, with each config pointing at the lighthouse; to do it for another site, repeat the same steps: lighthouse, certificates, config entries, client installed.

### Note to Mara (Museum Firewall)
To reach the sculpture and the dashboard without opening a hole in the museum firewall, each device that needs access runs a client that initiates an encrypted tunnel outward—no inbound port is opened on the museum firewall. The client on the sculpture side and the client on the dashboard side both check in with a public "address book" (the lighthouse), which tells them where the other side appears to be, and then they attempt a direct encrypted conversation. You can now see the sculpture feed and the dashboard from campus, home, or mobile, which you could not do before without a VPN or a fixed IP. Nothing in the museum network changed: firewall rules, internal addresses, and topology are untouched, and no network administrator had to reconfigure anything. One limit you will notice is that both ends must run the client—if the dashboard side does not have it, you see nothing. Also, if the two ends cannot connect directly and traffic goes through the relay, it will be noticeably slower than a path on the same LAN.

*(Supporting diagrams/screenshots in [./pictures/](./pictures/))*

### Bundle Credential & Leak Impact
**Which file in the bundle is the credential, and what happens if it leaks?**
The **private key (`host.key`)** is the secret credential. If it leaks (along with the host certificate), an attacker can impersonate this router node on the mesh—receiving traffic meant for `10.100.0.19` and accessing any services allowed by this node's firewall groups. To contain a leak, the compromised certificate must be added to the CA's blocklist (`pki.blocklist`) across the mesh and a fresh key/certificate pair must be issued.

---

<a id="task-5"></a>
## Task 5 — Overlay Throughput Measurements (`iperf3`)

**Proves:** [LG1](#lg1)

In order to test the overlay network, we first pinged it and then ran the following `iperf3` tests:

```bash
iperf3 -c 10.100.1.1 -t 10          # uplink
iperf3 -c 10.100.1.1 -t 10 -R       # downlink
iperf3 -c 10.100.1.1 -t 10 -P 4     # parallel streams

# LAN baseline, for comparison: run iperf3 -s on the router, then
iperf3 -c 192.168.14.1 -t 10
```

The last test initially failed with `Connection refused` because `iperf3 -s` has to run as a separate server process in a second terminal window (Kelvin from another group pointed this out).

```text
root@OpenWrt:~# iperf3 -c 192.168.14.1 -t 10
iperf3: error - unable to connect to server - server may have stopped running or use a different port, firewall issue, etc.: Connection refused

root@OpenWrt:~# iperf3 -c 10.100.1.1 -t 10
Connecting to host 10.100.1.1, port 5201
[  4] local 10.100.0.19 port 37334 connected to 10.100.1.1 port 5201
[ ID] Interval           Transfer     Bitrate         Retr
[  4]   0.00-10.00  sec  4.12 MBytes  3.46 Mbits/sec    0            sender
[  4]   0.00-11.05  sec  4.00 MBytes  3.04 Mbits/sec                  receiver

root@OpenWrt:~# iperf3 -c 10.100.1.1 -t 10 -R
Connecting to host 10.100.1.1, port 5201
Reverse mode, remote host 10.100.1.1 is sending
[  4] local 10.100.0.19 port 42222 connected to 10.100.1.1 port 5201
[ ID] Interval           Transfer     Bitrate
[  4]   0.00-9.54   sec  4.12 MBytes  3.63 Mbits/sec                  receiver

root@OpenWrt:~# iperf3 -c 10.100.1.1 -t 10 -P 4
Connecting to host 10.100.1.1, port 5201
[ ID] Interval           Transfer     Bitrate         Retr
[SUM]   0.00-5.84   sec  3.00 MBytes  4.31 Mbits/sec    0             sender

root@OpenWrt:~# iperf3 -s
-----------------------------------------------------------
Server listening on 5201 (test #1)
-----------------------------------------------------------
Accepted connection from 192.168.14.1, port 58544
[  5] local 192.168.14.1 port 5201 connected to 192.168.14.1 port 58548
[ ID] Interval           Transfer     Bitrate
[  5]   0.00-10.01  sec   428 MBytes   359 Mbits/sec                  receiver
```

### Measurement Discussion
- **Overlay path (`10.100.0.19` → `10.100.1.1`):** Achieved ~3.0–3.6 Mbit/s single-stream and ~4.3 Mbit/s with 4 parallel streams. This shows where the path stops behaving like a local LAN: encryption overhead on the router's CPU, WAN uplink limits, and potential relay hops cap throughput well below local speeds.
- **Local baseline (`192.168.14.1`):** Reached **359 Mbit/s**. Note that in this run both client and server ran on the router itself (`192.168.14.1` → `192.168.14.1`, loopback), so this reflects the router's local TCP stack rather than a physical Wi-Fi/Ethernet hop—still illustrating that the bottleneck in the overlay test is the encrypted tunnel/WAN path, not local socket processing.

---

## Reflection 4

[Reflection 4](../Reflections/ref04.md)
