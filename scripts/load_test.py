import requests
import time

URL = "http://localhost:80/status"

print("Iniciando pruebas de carga...\n")

for i in range(200):
    try:
        r = requests.get(URL, timeout=1)
        print(i, r.json())
    except:
        print(i, "timeout")

time.sleep(1)
print("\nPrueba finalizada.")
