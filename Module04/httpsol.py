import time
import random
import requests

URL = "http://ulno-oldplex04.hsbi01.ulno.mesh:18080/warehouse/temp"

session = requests.Session()
session.headers.update({"Connection": "close"})

temp = 20.0

while True:
    temp += random.uniform(-0.5, 0.5)
    payload = {"temp": round(temp, 2)}

    try:
        response = session.post(URL, json=payload, timeout=(3, 10))
        ok = response.status_code in (200, 201, 202, 204)
        print(f"{':D' if ok else '!'} Sent: {payload} | Status: {response.status_code} | Body: {response.text[:100]!r}")
    except requests.Timeout:
        print(f"Timeout sending {payload}")
    except requests.RequestException as e:
        print(f"Request failed: {e}")

    time.sleep(2)