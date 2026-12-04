import json, random, time
import paho.mqtt.client as mqtt

BROKER, BASE = "192.168.14.1", "cold/ac"      # the router's address, from Task 1
state = {"power": "on", "target": 4.0}
temp = -1.0

def on_message(c, userdata, msg):             # Befehle auf cold/ac/set/+
    cmd, val = msg.topic.rsplit("/", 1)[-1], msg.payload.decode().strip()
    if cmd == "power" and val in ("on", "off"):
        state["power"] = val
        c.publish(f"{BASE}/state/power", val, qos=1, retain=True)
    elif cmd == "target":
        try: state["target"] = float(val)
        except ValueError: return
    print("command:", cmd, val, state)

c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="ac-sim")
c.will_set(f"{BASE}/status", "offline", qos=1, retain=True)
c.on_message = on_message
c.connect(BROKER, 1883, 10)                    # keepalive 10 s
c.publish(f"{BASE}/status", "online", qos=1, retain=True)
c.publish(f"{BASE}/state/power", state["power"], qos=1, retain=True)
c.subscribe(f"{BASE}/set/+", qos=1)
c.loop_start()                                 # Netzwerk im Hintergrund, damit wir senden können

try:
    while True:
        if state["power"] == "on":             # Kompressor zieht zur Zieltemperatur
            temp += (state["target"] - temp) * 0.1 + random.uniform(-0.2, 0.2)
        else:                                  # aus -> wird langsam wärmer
            temp += 0.15 + random.uniform(-0.1, 0.1)
        c.publish(f"{BASE}/env/temp", json.dumps({"temp": round(temp, 2), "ts": time.time()}))
        print(f"{temp:6.2f} °C  power={state['power']}")
        time.sleep(2)
except KeyboardInterrupt:
    print(f"{time.time():.3f} stop")
    c.disconnect()                             # comment this line out for case 2