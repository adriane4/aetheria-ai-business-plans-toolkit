"""Open-source break-even & minimum floor pricing calculator (MIT)."""
import math

def analyze_unit_economics(startup_rwf: float, fixed_monthly_rwf: float, price_rwf: float, cost_rwf: float) -> dict:
    margin = price_rwf - cost_rwf
    if margin <= 0:
        return {'feasible': False, 'reason': 'price_must_exceed_cost'}
    return {
        'feasible': True,
        'unit_margin_rwf': round(margin, 2),
        'gross_margin_pct': round((margin / price_rwf) * 100, 2),
        'monthly_breakeven_units': math.ceil(fixed_monthly_rwf / margin),
        'capital_payback_units': math.ceil((startup_rwf + fixed_monthly_rwf) / margin),
        'recommended_floor_rwf': max(1000, math.ceil((cost_rwf * 2.2) / 100) * 100),
    }

if __name__ == '__main__':
    print(analyze_unit_economics(500_000, 120_000, 3_500, 400))
