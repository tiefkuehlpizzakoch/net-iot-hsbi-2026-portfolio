# Module 7 — IoT Frameworks: Demands, Devices, and the Quickstart

> **Name:** Julius Zünkeler

## Learning Goals

<a id="lg1"></a>
### LG1 — Demands

> Derive demands from a fleet case and put a reference next to each.

**Evidence:** [Task 1](#task-1)

<a id="lg2"></a>
### LG2 — Framework Quickstart

> Run your own board through a framework quickstart: system, node, serial flash, one OTA.

**Evidence:** [Task 2](#task-2) (workflow overview & shared pod serial-flash evidence)

<a id="lg3"></a>
### LG3 — Framework Comparison

> Compare frameworks — and an AI agent alone — against the same demands, with evidence.

**Evidence:** [Task 3](#task-3) (comparison matrix, desk research, license overview & pod baseline results)

<a id="lg4"></a>
### LG4 — Project Gaps

> Name the gaps your project has to close.

**Evidence:** [Task 4](#task-4)

---

<a id="task-1"></a>
## Task 1 — Fleet Demands

**Proves:** [LG1](#lg1)

### Case & Stakeholder
- **Case:** Default case (Stadtwerke Gütersloh scaling from 1 M5Stack node to 30 nodes across four districts)
- **Stakeholder:** Petra Sommer (Network Operations Lead)
- **Deadline:** Before the heating season
- **Uncosted Wish:** A 5-year historical data archive for the auditor

### My 10 Individual Demands

| No. | Priority | Demand | Reference |
| --- | --- | --- | --- |
| 1 | **Must** | Update firmware and thresholds remotely without visiting basements or using USB cables. | MQTT / OTA protocol |
| 2 | **Must** | Give each device a unique ID from its hardware so cloned images and spare parts never share the same name. | MAC address / provisioning script |
| 3 | **Must** | Run the whole system on local city servers with free open-source tools and no cloud or paid subscription. | Local broker and dashboard setup |
| 4 | **Must** | Do not hard-code passwords in the code, and change the old Wi-Fi password that the contractor still knows. | Config partition / security notes |
| 5 | **Must** | Make offline devices pull the latest threshold when they reconnect instead of using old local values. | MQTT retained messages / QoS 1 |
| 6 | **Must** | Show when a device goes offline so old numbers do not look like live data. | MQTT Last Will and Testament (LWT) |
| 7 | **Must** | Record which firmware version and threshold made each report so everything can be proven in April. | Version tag / report log |
| 8 | **Should** | Read data from the 1998 Modbus meter and vendor gateways into the same local system. | Modbus-to-MQTT bridge (Module 6) |
| 9 | **Should** | Mount devices in the protected building without drilling holes. | Site installation guide |
| 10 | **Nice** | Keep five years of history data for the auditor if storage allows it. | Database retention setting |

### Primary Responsibility Layer

| Layer | Demands | Reason |
| --- | --- | --- |
| **Runs on the device** | 1, 2, 4, 5, 6, 7 | The node holds its hardware identity, applies OTA updates/thresholds, keeps secrets out of code, and reports version & LWT status. |
| **Runs on a server / gateway** | 1, 3, 5, 6, 7, 8, 10 | Local broker, retained state, dashboard offline indicators, Modbus bridging, report logging, and long-term storage live on local infrastructure. |
| **Organisational / physical** | 3, 4, 9, 10 | Open-source/no-cloud policy, credential rotation after contractor exit, non-invasive mounting rules, and retention budget. |

### Merged Pod Demands (Top 7 Must-Haves)

1. **Must:** Update firmware and thresholds remotely without visiting basements or using USB cables *(Reference: MQTT / OTA protocol)*.
2. **Must:** Give each device a unique ID from its hardware so cloned images and spare parts never share the same name *(Reference: MAC address / provisioning script)*.
3. **Must:** Run the whole system on local city servers with free open-source tools and no cloud or paid subscription *(Reference: local broker and dashboard setup)*.
4. **Must:** Do not hard-code passwords in the code, and change the old Wi-Fi password that the contractor still knows *(Reference: config partition / security notes)*.
5. **Must:** Make offline devices pull the latest threshold when they reconnect instead of using old local values *(Reference: MQTT retained messages / QoS 1)*.
6. **Must:** Show when a device goes offline so old numbers do not look like live data *(Reference: MQTT Last Will and Testament)*.
7. **Must:** Record which firmware version and threshold made each report so everything can be proven in April *(Reference: version tag / report log)*.

*(Final class demand list reference: [Class SciEbo document](https://hsbi.sciebo.de/s/LKHSXgT3tYjK56b))*

---

<a id="task-2"></a>
## Task 2 — Framework Quickstart (IoTempower)

**Proves:** [LG2](#lg2)

### What the Framework Provides
Based on the [IoTempower Quickstart](https://github.com/iotempire/iotempower/blob/master/doc/quickstart.rst) and [Deployment Documentation](https://github.com/iotempire/iotempower/blob/master/doc/deployment-process.rst):

| File / Command | Purpose |
| --- | --- |
| `system.conf` | System-wide Wi-Fi and broker configuration; kept outside Git so credentials are not committed. |
| `node.conf` | Selects the target board (e.g. `m5sticks3` for an M5StickC S3). |
| `setup.cpp` | Declares connected sensors/actuators and their behavior. |
| `deploy serial` | Compiles and flashes the initial firmware over USB. |
| `deploy` | Pushes a new firmware image over the network to an OTA-capable node. |
| `build/` | Generated PlatformIO project, dependencies, and runtime (derived artifact, not source of truth). |

### Shared Pod Evidence & Status
A shared pod IoTempower deployment log (recorded with Shuofeng Liu) shows a successful serial flash for `m5sticks3`: firmware reached 100%, written hashes were verified, the board reset via RTS, and deployment finished with `SUCCESS` (33.638 s) with OTA updates enabled.

| Step | Status |
| --- | --- |
| System & node setup (`system.conf`, `node.conf`, `setup.cpp`) | Workflow understood from documentation; no personal log saved. |
| Initial serial flash (`deploy serial`) | Demonstrated in shared pod flash log (`m5sticks3`, `SUCCESS`). |
| One value out, one command in | Not yet documented with a personal board capture. |
| Wireless OTA update (`deploy`) | OTA enabled in the flashed image; an actual post-reboot wireless update test is still pending. |

*Note:* Having OTA enabled in the initial flash is not yet proof of a working OTA update — full proof requires making an observable change, running `deploy` without the USB cable, and verifying the changed behavior/MQTT output after reboot.

---

<a id="task-3"></a>
## Task 3 — Framework & AI-Agent Comparison

**Proves:** [LG3](#lg3)

### Comparison Matrix (Provisional 12 Demands)
Based on our shared pod comparison (ratings: `met` = documented full capability, `partly` = subset, `no` = absent in scoped baseline, `?` = unverified):

| Draft ID | Demand | IoTempower | MicroPython | AI agent alone |
| --- | --- | :---: | :---: | :---: |
| 1 | Consistent firmware versions | partly | ? | partly |
| 2 | Keep secrets out of code and Git | partly | partly | partly |
| 3 | Remote configuration | partly | partly | partly |
| 4 | Run locally without a cloud service | met | partly | partly |
| 5 | Commercial use of the core license | met | met | ? |
| 6 | Uniform sensor and actuator access | met | partly | ? |
| 7 | Update several nodes over the air | partly | no | ? |
| 8 | Unique device IDs and conflict alerts | partly | partly | partly |
| 9 | Driver support | partly | partly | ? |
| 10 | System and framework documentation | partly | partly | partly |
| 11 | Heartbeat and offline detection | ? | partly | partly |
| 12 | System and device management | partly | no | partly |

### Desk Research Across Frameworks

| Framework | Configuration | OTA / Deployment | MQTT / Integration | Secrets / Recovery | Main Caution |
| --- | --- | --- | --- | --- | --- |
| **IoTempower** | `system.conf`, `node.conf`, `setup.cpp`; generates PlatformIO project + MQTT runtime. | `deploy serial` first, then `deploy` over Wi-Fi. | Built-in MQTT runtime and structured node/device topics. | Keep `system.conf` out of Git; recovery via redeploy or USB serial flash. | Do not assume automatic fleet-wide rollback. |
| **ESPHome** | YAML generates firmware. | Built-in OTA component; Safe Mode for recovery. | Native MQTT support (state/command topics, birth & LWT). | `secrets.yaml` / `!secret` excluded from Git. | Mixed license (C++/runtime GPLv3; Python parts MIT). |
| **Tasmota** | Prebuilt firmware configured via WebUI, commands, MQTT, and Rules. | WebUI Firmware Upgrade (OTA server or binary upload). | MQTT is a primary protocol; supports unique `Topic` per device. | WebUI admin is unprotected by default; plain HTTP offers weak protection. | GPL-3.0-only license. |
| **MicroPython** | Python scripts on a MicroPython image. | `mpremote` over serial; fleet OTA requires extra tooling/code. | MQTT via `umqtt.simple`. | Identity, secrets, rollout, rollback, and inventory must be built manually. | Core is MIT; ports/libraries may differ. |
| **AI agent alone** | Drafts code/config, but is not a persistent runtime or fleet manager. | No built-in OTA mechanism. | Can draft MQTT code/topics, which still must be built and verified. | Secrets, identity, inventory, and recovery all need manual implementation. | No single project license; check generated dependencies. |

### License Overview

| Framework | License | Commercial Consideration |
| --- | --- | --- |
| **IoTempower** | MIT | Permissive; retain copyright and license notices. |
| **ESPHome** | Mixed (C++/runtime GPLv3; Python/other MIT) | Check GPLv3 compliance if distributing compiled firmware. |
| **Tasmota** | GPL-3.0-only | Source disclosure and license-notice obligations on distribution. |
| **MicroPython** | MIT (core) | Permissive for core; verify port and third-party library licenses. |
| **AI agent alone** | None (depends on output) | Check model terms and licenses of all generated dependencies. |

### Pod Hands-On Observations & Conclusion
- **AI-agent baseline (Shuofeng Liu):** Verified locally in Python against a local Mosquitto broker on `127.0.0.1:18884`. An AI-generated baseline could produce working building blocks — externalized JSON secrets excluded via `.gitignore`, simulated version/threshold tracking, and local QoS 1 MQTT pub/sub. However, it does **not** provide fleet-wide orchestration, hardware driver integration, conflict alarms, or real OTA deployment out of the box.
- **MicroPython hands-on test (Maksym):** In direct testing, the main friction was not runtime speed, but the unintuitive initial setup — even though MicroPython targets small projects, getting the environment and board set up cleanly required disproportionate effort.

**Summary:**
- **IoTempower** removes repetitive device/MQTT boilerplate and standardizes node deployment.
- **MicroPython** offers flexibility, but has an unintuitive setup and requires building fleet management, OTA, and inventory yourself.
- **An AI agent alone** accelerates prototyping and documentation, but still needs a real runtime and operational management layer.

---

<a id="task-4"></a>
## Task 4 — Project Gap List

**Proves:** [LG4](#lg4)

For our shared project — **[Smart Cat Bowl](https://github.com/martin11110365-hub/katzenfutter-automat)** — generic device frameworks and MQTT transport are not enough. Three application-specific gaps must be closed in custom integration logic:

| Gap | Why a Generic Framework Is Not Enough | How the Project Addresses It |
| --- | --- | --- |
| **1. Reliable weight interpretation** | A framework transports raw scale values, but cannot decide whether the bowl is present or whether a reading has settled. | Validate `Futter`, `Gesamt`, and `Napf`, ignore retained stale values, require stable samples (3 readings within 0.5 g over ≥ 3.5 s), and reset stale state on timeout. |
| **2. Feeding/refill event detection & history** | A raw weight change is not automatically a meal; the system needs domain rules for eating, refilling, and bowl removal. | Derive eating/refill/removal events from stable readings, log events to a CSV journal, compute statistics, and trigger a camera snapshot on eating events. |
| **3. Safe feeding control & failure verification** | MQTT delivers a dispense command, but cannot verify safety preconditions or confirm that food actually dropped. | Enforce device online status (LWT), bowl presence, stable weight, token/cooldown/daily limits, journal commands before execution, and verify a weight increase afterwards. |

### Concrete Hardware & Subsystem Integration Gaps
In addition to the backend logic above, the team still needs to close end-to-end integration across the target hardware/software stack:
- **Motor control:** Reliable motor actuation via M5Stick running MicroPython.
- **Weight sensing:** Stable scale telemetry via M5Stick integrated into the MQTT pipeline.
- **Camera integration:** Working camera capture via the Java framework, triggered by feeding events.

*Attribution note:* The Node-RED backend flow implementing these validation, journaling, and API rules against Tasmota scale telemetry (`tele/pod-martin-tasmota/WAAGE` and `/LWT`) was developed by Shuofeng Liu in the shared repository; full end-to-end hardware integration (motor, scale, camera, frontend) is a joint team task.

---

## Reflection 7

[Reflection 7](../Reflections/ref07.md)

---

## Sources

- [Official Module 7 Workbook](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-networking-iot-10d/modules/07-fleet-management-and-iotempower.md)
- [IoTempower Quickstart](https://github.com/iotempire/iotempower/blob/master/doc/quickstart.rst) & [Deployment Process](https://github.com/iotempire/iotempower/blob/master/doc/deployment-process.rst)
- [ESPHome Documentation (OTA, MQTT, Secrets)](https://esphome.io/)
- [Tasmota Documentation (WebUI, MQTT, Upgrading)](https://tasmota.github.io/docs/)
- [MicroPython `mpremote`](https://docs.micropython.org/en/latest/reference/mpremote.html)
