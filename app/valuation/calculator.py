from app.config import Config


def compute_depreciation(age_years: int, asset_type: str) -> float:
    """
    Config-driven depreciation model
    """

    if age_years is None:
        return 0.0

    # cap age
    age = min(age_years, Config.MAX_AGE_CAP)

    if Config.DEPRECIATION_MODE == "linear":
        rate = Config.DEFAULT_DEPRECIATION_RATE * age
        return min(rate, 0.95)  # never exceed 95%

    # fallback
    return 0.0


def value_assets(assets: list[dict]) -> dict:
    """
    Compute fair value + insurance value dynamically
    """

    results = []
    total_replacement = 0
    total_fair = 0

    for a in assets:

        replacement = a.get("replacement_cost") or 0

        depreciation = compute_depreciation(
            a.get("age_years"),
            a.get("type")
        )

        fair_value = replacement * (1 - depreciation) * Config.FAIR_VALUE_ADJUSTMENT
        insurance_value = replacement * Config.INSURANCE_MULTIPLIER

        total_replacement += replacement
        total_fair += fair_value

        results.append({
            **a,
            "depreciation_rate": round(depreciation, 3),
            "fair_value": round(fair_value, 2),
            "insurance_value": round(insurance_value, 2),
        })

    return {
        "assets": results,
        "summary": {
            "total_replacement_cost": total_replacement,
            "total_fair_value": round(total_fair, 2)
        }
    }