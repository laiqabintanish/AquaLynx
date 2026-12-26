import json
import os
import urllib.request
from datetime import datetime, timezone

SUPABASE_URL = os.environ["SUPABASE_URL"].rstrip("/")
SUPABASE_SECRET_KEY = os.environ["SUPABASE_SECRET_KEY"]

BUOYS = [
    {"buoy_id": "AQ-01", "zone": "Doha Corniche", "salinity": 39.2, "ph": 8.1, "temp_c": 26.4, "turbidity": 1.8, "plume_alert": False},
    {"buoy_id": "AQ-02", "zone": "The Pearl-Qatar", "salinity": 39.6, "ph": 8.0, "temp_c": 26.9, "turbidity": 2.4, "plume_alert": False},
    {"buoy_id": "AQ-03", "zone": "West Bay Lagoon", "salinity": 40.1, "ph": 7.9, "temp_c": 27.2, "turbidity": 4.9, "plume_alert": True},
]

def main():
    now = datetime.now(timezone.utc).isoformat()
    payload = [{**b, "recorded_at": now} for b in BUOYS]

    req = urllib.request.Request(
        f"{SUPABASE_URL}/rest/v1/buoy_readings",
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "apikey": SUPABASE_SECRET_KEY,
            "Authorization": f"Bearer {SUPABASE_SECRET_KEY}",
            "Content-Type": "application/json",
            "Prefer": "return=minimal",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        print(f"Inserted {len(payload)} rows. Status: {resp.status}")

if __name__ == "__main__":
    main()
