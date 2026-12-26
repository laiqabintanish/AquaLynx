import json
import os
import random
import urllib.error
import urllib.request
from datetime import datetime, timezone

SUPABASE_URL = os.environ["SUPABASE_URL"].rstrip("/")
SUPABASE_KEY = os.environ["SUPABASE_SECRET_KEY"]

BUOYS = [
    ("AQ-01", "Zone A", 25.35, 51.55),
    ("AQ-02", "Zone B", 25.40, 51.60),
    ("AQ-03", "Zone C", 25.45, 51.65),
]


def main():
    now = datetime.now(timezone.utc).isoformat()
    rows = []

    for buoy_id, zone, lat, lon in BUOYS:
        turbidity = round(random.uniform(1.0, 12.0), 2)
        plume_alert = turbidity > 8.0
        if plume_alert:
            health_status = "Critical"
        elif turbidity > 5.0:
            health_status = "Warning"
        else:
            health_status = "Optimal"

        rows.append({
            "buoy_id": buoy_id,
            "zone_name": zone,
            "latitude": lat,
            "longitude": lon,
            "salinity_ppt": round(random.uniform(35.0, 40.0), 2),
            "ph_level": round(random.uniform(7.8, 8.3), 2),
            "temp_c": round(random.uniform(22.0, 31.0), 2),
            "turbidity_ntu": turbidity,
            "health_status": health_status,
            "plume_alert": plume_alert,
            "recorded_at": now,
        })

    url = f"{SUPABASE_URL}/rest/v1/buoy_readings"
    data = json.dumps(rows).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        method="POST",
        headers={
            "apikey": SUPABASE_KEY,
            "Authorization": f"Bearer {SUPABASE_KEY}",
            "Content-Type": "application/json",
            "Prefer": "return=minimal",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            print("Inserted rows:", resp.status)
    except urllib.error.HTTPError as e:
        print("SUPABASE ERROR:", e.code, e.read().decode("utf-8", errors="replace"))
        raise


if __name__ == "__main__":
    main()
