# Learning Goals
## LG1
<Place fieldbus protocols (Modbus RTU/TCP, OPC-UA, CAN, EtherCAT, TSN) on the layers and justify one choice per job.>

Evidence: Task 1 

## LG2
<Explain determinism: why a motion-control loop cannot run over ordinary Wi-Fi/TCP, and what EtherCAT and TSN change.>

Evidence: Task 2

## LG3
<Explain the wrapper as three translations - register → named field, polling → publish, device → topic - and say what it loses.>

Evidence: Task 3

## LG4
<Build a Modbus → MQTT bridge against a simulated meter.>

Evidence: Task 1

Task 1:
> Job 1: log temperature and power every 5 s for a dashboard.
> Job 2: emergency-stop a blade and keep two conveyor axes in step.

> Job 1: wifi + MQTT -> save ressources, 
> Job 2: EtherCAT -> real time capabilities to synchronise axes.

Task 2:

Task 3: 
>The raw binary PDU itself: function code + data, with no "meaning" attached. What travels on the wire is only a sequence of bytes—03 means "read holding registers," but the byte itself doesn't carry the label "temperature" or "power." That meaning is an agreement between the two devices' register maps, and it never appears in the video's animation or the wire. Additionally, there are the silent CRC check bits for RTU (2 bytes) or the MBAP header for TCP (7 bytes of transaction ID, protocol ID, length, unit ID)—the video typically draws "address/function/data" but the actual wire also carries error-checking or transport-wrapper overhead. >Who decides the meaning of a bit—the device or the reader? >The slave device (and its documentation/manual) decides, not the Modbus protocol. Modbus defines four data tables (coils, discrete inputs, input registers, holding registers), but which register address stores temperature and which stores power is entirely up to the device manufacturer's register map. The reader (master) only knows "I'm reading holding register 40001"; whether that 16-bit value means °C or kW depends on what the slave device says in its documentation. This is precisely the source of the common Modbus pitfall "reading one register off". 







