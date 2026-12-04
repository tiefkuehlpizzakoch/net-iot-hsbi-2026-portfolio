import time
import random
import requests

URL = "http://ulno-oldplex04.hsbi01.ulno.mesh:18080/warehouse/temp"

temp = 20.0

while True:
    temp += random.uniform(-0.5, 0.5)
    payload = {"temp": round(temp, 2)} 

    response = requests.post(URL, json=payload)
    print(f"Gesendet: {payload} | Status: {response.status_code}")

    time.sleep(2)