"""
Edge & Heat — 100 kW Direct Liquid Cooling (DLC) Sizing Calculator
Calculates recoverable thermal power, water flow rate, annual heat revenue,
and basic industrial gas savings for a series-loop preheating setup.
"""

def calculate_dlc_module(
    it_power_kw: float = 100.0,
    dlc_capture_ratio: float = 0.80,
    t_in_c: float = 15.0,
    t_out_c: float = 45.0,
    nominal_hours_per_year: int = 6570,
    avg_it_load: float = 0.75,
    heat_price_eur_per_mwh: float = 35.0,
    boiler_efficiency: float = 0.90,
    gas_price_eur_per_mwh: float = 75.0,
) -> dict:
    # Thermal power captured by cold plates
    p_th_kw = it_power_kw * dlc_capture_ratio

    # Water flow rate (m3/h): P(kW) / (1.163 * delta_T)
    delta_t = t_out_c - t_in_c
    flow_rate_m3h = p_th_kw / (1.163 * delta_t)

    # Annual delivered thermal energy (MWh)
    annual_heat_mwh = (p_th_kw * nominal_hours_per_year * avg_it_load) / 1000.0
    annual_heat_revenue = annual_heat_mwh * heat_price_eur_per_mwh

    # Industrial client gas savings
    avoided_gas_mwh = annual_heat_mwh / boiler_efficiency
    gross_gas_savings = avoided_gas_mwh * gas_price_eur_per_mwh
    net_client_savings = gross_gas_savings - annual_heat_revenue

    return {
        "thermal_power_kw": round(p_th_kw, 2),
        "water_flow_rate_m3h": round(flow_rate_m3h, 2),
        "annual_heat_mwh": round(annual_heat_mwh, 1),
        "annual_heat_revenue_eur": round(annual_heat_revenue, 0),
        "avoided_gas_mwh": round(avoided_gas_mwh, 1),
        "net_client_savings_eur": round(net_client_savings, 0),
    }


if __name__ == "__main__":
    res = calculate_dlc_module()
    print("=== Edge & Heat — 100 kW DLC Module ===")
    for k, v in res.items():
        print(f"{k}: {v}")
