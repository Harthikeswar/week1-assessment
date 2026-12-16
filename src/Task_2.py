import csv, json, os
import requests
from dotenv import load_dotenv
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

load_dotenv()
api_key = os.getenv("API_KEY")
print("API key loaded:", bool(api_key))

with open(ROOT / "data" / "employees.csv", newline="") as f:
    rows = list(csv.DictReader(f))
for r in rows:
    r["id"] = int(r["id"]); r["salary"] = int(r["salary"])

with open(ROOT / "data" / "employees.json", "w") as f:
    json.dump(rows, f, indent=2)

high = [r for r in rows if r["salary"] > 50000]
with open(ROOT / "data" / "high_earners.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader(); w.writerows(high)
print(f"Rows read: {len(rows)} | High earners: {len(high)}")

API_URL = "https://jsonplaceholder.typicode.com"
try:
    r = requests.get(f"{API_URL}/users", timeout=5)
    r.raise_for_status()
    users = r.json()
    for u in users[:3]:
        print(f"{u['id']} - {u['name']} - {u['email']}")

    cleaned = [{
        "id": u.get("id"),
        "name": u.get("name"),
        "city": u.get("address", {}).get("city"),
        "lat": u.get("address", {}).get("geo", {}).get("lat"),
        "company": u.get("company", {}).get("name"),
    } for u in users]
    with open(ROOT / "data" / "users.json", "w") as f:
        json.dump(cleaned, f, indent=2)

    r404 = requests.get(f"{API_URL}/users/9999", timeout=5)
    if r404.status_code == 404:
        print("/users/9999 -> 404 Not found")
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Connection error")
except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)