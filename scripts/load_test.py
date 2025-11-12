import requests
import concurrent.futures

URL = "http://localhost/status"

def test_request(i):
    try:
        r = requests.get(URL)
        return f"Petición {i}: {r.json()}"
    except Exception as e:
        return f"Error {i}: {e}"

if __name__ == "__main__":
    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
        results = executor.map(test_request, range(1, 51))
    for res in results:
        print(res)
