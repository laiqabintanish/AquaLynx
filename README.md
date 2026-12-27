# AquaLynx

Automated IoT-style coastal telemetry pipeline and live dashboard for monitoring synthetic marine buoy readings (AQ-01, AQ-02, AQ-03).

## Live Dashboard
- **URL:** https://laiqabintanish.github.io/AquaLynx/

## System Flow

    GitHub Actions (simulate_buoys.py, every 6h)
            |  writes via SUPABASE_SECRET_KEY
            v
    Supabase PostgreSQL (public.buoy_readings)
            |  RLS enabled · SELECT-only for anon
            v
    View: public.latest_buoy_readings (security_invoker = true)
            |  REST API fetch (anon / publishable key)
            v
    GitHub Pages Dashboard (index.html + Chart.js + Leaflet)

## Architecture
- **Ingestion (GitHub Actions):** `simulate_buoys.py` runs on a 6-hour schedule (`0 */6 * * *`) with manual `workflow_dispatch` support, writing validated readings to Supabase using `SUPABASE_SECRET_KEY`.
- **Database & Security (Supabase PostgreSQL):** `public.buoy_readings` enforces data integrity with `CHECK` constraints and Row Level Security (RLS). A `security_invoker = true` view (`public.latest_buoy_readings`) exposes the latest reading per buoy using a read-only `SELECT` policy for `anon` and `authenticated`.
- **Frontend (GitHub Pages):** Single-file HTML/JS dashboard featuring live status cards, manual refresh, a 48-hour turbidity trend chart (Chart.js), and a coastal zone map (Leaflet).

## Disclaimer
Telemetry and buoy coordinates (AQ-01, AQ-02, AQ-03) are synthetically generated every 6 hours for demonstration purposes.
