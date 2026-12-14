# Learning Goals
## LG 1
> Derive demands from a fleet case and put a reference next to each.

Evidence:

## LG 2
> Run your own board through a framework quickstart: system, node, serial flash, one OTA.

Evidence:

## LG 3
> Compare frameworks - and an AI agent alone - against the same demands, with evidence.

Evidence: 

## LG 4
> Name the gaps your project has to close.

Evidence:



### Task 1
I chose the default case, with Petra Sommer. 
Deadline: before the heating season.
Uncosted Wish: A 5-year historical data archive for the auditor.


My 10 Demands: 
> 1. Must: Update firmware and thresholds remotely without visiting basements or using USB cables (Reference: MQTT / OTA protocol).

> 2. Must: Give each device a unique ID from its hardware so cloned images and spare parts never share the same name (Reference: MAC address / provisioning script).

> 3. Must: Run the whole system on local city servers with free open-source tools and no cloud or paid subscription (Reference: local broker and dashboard setup).

> 4. Must: Do not hard-code passwords in the code, and change the old Wi-Fi password that the contractor still knows (Reference: config partition / security notes).

> 5. Must: Make offline devices pull the latest threshold when they reconnect instead of using old local values (Reference: MQTT retained messages / QoS 1).

> 6. Must: Show when a device goes offline so old numbers do not look like live data (Reference: MQTT Last Will and Testament).

> 7. Must: Record which firmware version and threshold made each report so everything can be proven in April (Reference: version tag / report log).

> 8. Should: Read data from the 1998 Modbus meter and vendor gateways into the same local system (Reference: Modbus-to-MQTT bridge).

> 9. Should: Mount devices in the protected building without drilling holes (Reference: site installation guide).

> 10. Nice: Keep five years of history data for the auditor if storage allows it (Reference: database retention setting). 


8 most important merged Demands: 
> 1.⁠ ⁠Must: Update firmware and thresholds remotely without visiting basements or using USB cables (Reference: MQTT / OTA protocol).

> 2.⁠ ⁠Must: Give each device a unique ID from its hardware so cloned images and spare parts do not share the same name (Reference: MAC address / provisioning script).

> 3.⁠ ⁠Must: Run the whole system on local city servers with free open-source tools and no cloud or paid subscription (Reference: local broker and dashboard setup).

> 4.⁠ ⁠Must: Do not hard-code passwords in the code, and change the old Wi-Fi password that the contractor still knows (Reference: config partition / security notes).

> 5.⁠ ⁠Must: Make offline devices pull the latest threshold when they reconnect instead of using old local values (Reference: MQTT retained messages / QoS 1).

> 6.⁠ ⁠Must: Show when a device goes offline so old numbers do not look like live data (Reference: MQTT Last Will and Testament).

> 7.⁠ ⁠Must: Record which firmware version and threshold made each report so everything can be proven in April (Reference: version tag / report log).


