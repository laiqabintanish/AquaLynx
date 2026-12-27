# AquaLynx

Automated IoT-style coastal telemetry pipeline and live dashboard for monitoring synthetic marine buoy readings (`AQ-01`, `AQ-02`, `AQ-03`).

## Live Dashboard
- **URL:** https://laiqabintanish.github.io/AquaLynx/

## Architecture
- **Ingestion (GitHub Actions):** `simulate_buoys.py` runs on a 6-hour schedule (`0 */6 * * *`) with manual `workflow_dispatch` support, writing validated readings to Supabase using `SUPABASE_SECRET_KEY`.
- **Database & Security (Supabase PostgreSQL):** `public.buoy_readings` enforces data integrity with `CHECK` constraints and Row Level Security (RLS). A `security_invoker = true` view (`public.latest_buoy_readings`) exposes the latest reading per buoy using a read-only `SELECT` policy for `anon` and `authenticated`.
- **Frontend (GitHub Pages):** Single-file HTML/JS dashboard querying `latest_buoy_readings` over the Supabase REST API with status badges, plume alert indicators, and manual refresh.
