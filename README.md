# ENTSO-E Arbitrage Simulator & OZE Lead Gen Engine

## The Business Problem
With the shift to dynamic hourly electricity pricing (RCE) in Poland, estimating the real Return on Investment (ROI) for Battery Energy Storage Systems (BESS) is highly complex. Simultaneously, B2B/B2C sales teams struggle to capture qualified leads because standard "solar calculators" are outdated and don't provide real value to the end-user.

## The Solution
A dual-purpose Micro-SaaS platform. 
1. **For the User:** It acts as an independent auditor. Users input their quoted heat pump/PV prices, and an LLM (OpenAI) "roasts" the offer, checking for hidden margins. 
2. **For the Engineer/Sales Team:** It simulates 30-day battery arbitrage using real Day-Ahead market prices fetched from the ENTSO-E API, calculates exact daily savings, and generates a dynamic PDF report sent directly to the user's email via SMTP, capturing a highly qualified lead in the process.

## Tech Stack & Architecture
- **Frontend & App State:** `Streamlit`
- **Data Pipeline:** `pandas` for time-series aggregation of hourly prices and load profiles.
- **External APIs:** `ENTSO-E` (European electricity market), `Open-Meteo` (Weather/Wind correlation), `OpenAI` (JSON Mode for semantic offer validation), `Telegram API` (Instant lead alerts).
- **PDF Generation:** `reportlab` & `matplotlib` for dynamic chart rendering.

## Project Structure
```text
├── app.py                  # Main Streamlit UI, SMTP dispatch, and AI integration
├── update_market_data.py   # Data Fetcher: ENTSO-E daily price updater
├── main.py                 # CLI Orchestrator for local simulation testing
├── src/                    # Core backend modules
│   ├── entsoe_client.py    # ENTSO-E XML parsing and PT15M -> 60M aggregation
│   ├── analytics.py        # BESS arbitrage simulation and spread calculation
│   ├── report.py           # ReportLab PDF rendering with Matplotlib charts
│   ├── weather_client.py   # Open-Meteo integration
│   ├── config.py           # Environment variables and timezone settings
│   ├── pipeline.py         # ETL: Merges price and weather data into unified datasets
│   ├── load_profile.py     # Business logic: G11/G12 hourly distribution profiles
│   └── client_manual.py    # Mock data definitions for testing
├── requirements.txt        # Dependencies
└── data/                   # Output CSVs and static load profiles (G11/G12)
