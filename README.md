# Edge & Heat — DLC Micro-Datacenter Sizing Calculator

An open-source Python model for sizing **100 kW Direct Liquid Cooling (DLC)** modular GPU micro-datacenters coupled with industrial waste-heat recovery (series-loop water preheating from 15°C to 45°C).

## What it calculates
- Recoverable thermal power (80% capture ratio via cold plates)
- Secondary water flow rate (m³/h) for industrial preheating
- Annual thermal energy delivered (MWh) across operating regimes
- Estimated gas savings for the host industrial facility (laundries, pools, food processing)

## Quick start
```bash
python dlc_calculator.py
