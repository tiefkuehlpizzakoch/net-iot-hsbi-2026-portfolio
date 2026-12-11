
### LG1
> Place the bands and their costs: 2.4 GHz vs sub-GHz, range, duty cycle, interference.

Evidence: Task 1

### LG2
> Choose a radio per greenhouse job and defend each choice in one sentence.

Evidence: Task 1, Task 2

### LG3
> Send ESP-NOW frames and name what the stack skipped.

Evidence: Task 3. 

### LG4
> Bridge ESP-NOW into MQTT and measure the difference against Wi-Fi/MQTT.

Evidence: Task 2

### Study log

## Task 1
#### What does LoRa buy with its link budget, and what does it pay for it? 
> Buy: Much higher Range (comparison with LTE)
> Pay: Much lower Band Width (comparison with LTE)

#### What is a link budget - what does it do for LoRa, how do you compute it, and why is LoRa special compared with other radio technologies?
> Link Budget: Measured in DB. Used up by obstacles like trees walls etc. If Link budget is “used up” we cannot receive a signal. LoRa has a much higher Link Budget than for example LTE. 

> How to compute LoRa: 

> Why is LoRa special: Achieves much higher LinkBudget by limiting its band width.

> Low Power Wider Area Network. We Want Low Power but wide Area. This is why we need to limit Band width. 

#### Which problem does ESP-NOW simply not have, and which one does it hand you instead?
>Does not have: Massive connection and protocol overhead (no handshake, no association/routing overhead, unlike standard Wi-Fi or BLE mesh). Hands you instead: Very limited range and poor >obstacle penetration (uses standard 2.4 GHz band, heavily absorbed by walls and obstacles).

> Losses it must "pay": Free-space path loss (distance + frequency), plus real-world losses like foliage/obstruction attenuation, multipath fading, and cable/connector losses. In LoRa, the narrow > bandwidth and high spreading factor push receiver sensitivity very low (down to −137 dBm), which is what "creates" most of that large budget in the first place .

#### The budget is about 155 dB - what does the signal spend it on between the transmitter and the receiver? Name the losses and the gains.

> The link budget gains that add power back into the signal come from the transmitter and receiver antenna gains (GTX and GRX), along with any optional hardware amplifiers such as a low-noise amplifier at the receiver or a power amplifier at the transmitter. The signal spends this budget on several inevitable losses along the way: cable and connector attenuation at both ends, free-space path loss as the wavefront naturally spreads across distance, absorption and obstruction from obstacles like walls, trees, and bodies, multipath fading and reflections, and an intentional fade margin reserved to account for environmental and weather variations.

## Task 2
> proof in pictures.

## Task 3
> proof in pictures.
