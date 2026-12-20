# Module 5 — Wireless Bands, LoRa & ESP-NOW

## Learning Goals

<a id="lg1"></a>
### LG1 — Frequency Bands & Trade-offs

> Place the bands and their costs: 2.4 GHz vs sub-GHz, range, duty cycle, interference.

**Evidence:** [Task 1](#task-1)

<a id="lg2"></a>
### LG2 — Radio Selection

> Choose a radio per greenhouse job and defend each choice in one sentence.

**Evidence:** [Task 1](#task-1), [Task 2](#task-2)

<a id="lg3"></a>
### LG3 — ESP-NOW

> Send ESP-NOW frames and name what the stack skipped.

**Evidence:** [Task 3](#task-3)

<a id="lg4"></a>
### LG4 — ESP-NOW to MQTT Bridge

> Bridge ESP-NOW into MQTT and measure the difference against Wi-Fi/MQTT.

**Evidence:** [Task 2](#task-2)

---

<a id="task-1"></a>
## Task 1 — LoRa Link Budget & ESP-NOW

**Proves:** [LG1](#lg1), [LG2](#lg2)

### What does LoRa buy with its link budget, and what does it pay for it?
- **Buys:** Much higher range (compared with LTE).
- **Pays:** Much lower bandwidth (compared with LTE).

### What is a link budget — what does it do for LoRa, how do you compute it, and why is LoRa special compared with other radio technologies?
- **Link budget:** Measured in dB. It represents the total attenuation a signal can survive (used up by distance and obstacles like trees, walls, etc.) before it can no longer be received. LoRa has a much higher link budget than, for example, LTE.
- **How to compute it:**
  $$\text{Link Budget (dB)} = P_{\text{TX}} + G_{\text{TX}} - L_{\text{TX}} + G_{\text{RX}} - L_{\text{RX}} - S_{\text{RX}}$$
  *(Simplified: Transmit Power in dBm minus Receiver Sensitivity in dBm, adjusted for antenna gains and cable/connector losses.)*
- **Why LoRa is special:** It achieves a much higher link budget by limiting its bandwidth and using a high spreading factor, which pushes receiver sensitivity very low (down to −137 dBm). As a **LPWAN** (*Low Power Wide Area Network*), the goal is low power over a wide area — which is why bandwidth is traded away.

### The budget is about 155 dB — what does the signal spend it on between the transmitter and the receiver? Name the losses and the gains.
- **Gains (add power back into the signal):** Transmitter and receiver antenna gains ($G_{\text{TX}}$ and $G_{\text{RX}}$), plus optional hardware amplifiers such as a low-noise amplifier (LNA) at the receiver or a power amplifier (PA) at the transmitter.
- **Losses (spend the budget along the path):**
  - Free-space path loss (distance + frequency as the wavefront spreads)
  - Absorption and obstruction from obstacles (walls, trees, foliage, bodies)
  - Multipath fading and reflections
  - Cable and connector attenuation at both ends
  - Fade margin reserved for environmental and weather variations

### Which problem does ESP-NOW simply not have, and which one does it hand you instead?
- **Does not have:** Massive connection and protocol overhead (no handshake, no association/routing overhead, unlike standard Wi-Fi or BLE mesh).
- **Hands you instead:** Very limited range and poor obstacle penetration, because it uses the standard 2.4 GHz band, which is heavily absorbed by walls and obstacles.

---

<a id="task-2"></a>
## Task 2 — Greenhouse Radio Selection & ESP-NOW/MQTT Bridge

**Proves:** [LG2](#lg2), [LG4](#lg4)

Proof in [./pictures/](./pictures/).

---

<a id="task-3"></a>
## Task 3 — ESP-NOW Frames

**Proves:** [LG3](#lg3)

Proof in [./pictures/](./pictures/).

---

## Reflection 6

[Reflection 6](../Reflections/ref06.md)
