import logging
import random
import time
import requests

URL = "http://ulno-oldplex04.hsbi01.ulno.mesh:18080/warehouse/temp"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
log = logging.getLogger(__name__)

_temp = 20.0


def load():
    """Send a random-walking temperature every 2s."""
    global _temp
    session = requests.Session()
    
    log.info("Starting loop... (Press Ctrl+C to stop)")
    
    try:
        while True:
            _temp += random.uniform(-0.5, 0.5) + 0.05 * (20.0 - _temp)
            payload = {"temp": round(_temp, 2)}
            
            try:
                r = session.post(URL, json=payload, timeout=(3, 10))
                ok = r.status_code in (200, 201, 202, 204)
                log.info("%s Sent: %s | Status: %s", ":D" if ok else "!", payload, r.status_code)
            except requests.Timeout:
                log.warning("Timeout sending %s", payload)
            except requests.RequestException as e:
                log.warning("Request failed: %s", e)
                
            time.sleep(2)
            
    except KeyboardInterrupt:
        log.info("Ctrl+C — stopping.")
    finally:
        session.close()


if __name__ == "__main__":
    load()