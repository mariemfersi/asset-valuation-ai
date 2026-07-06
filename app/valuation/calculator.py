from app.core.config import Config
from app.models.asset import Asset


def compute_depreciation(age_years: int, asset_type: str) -> float:
    """
    Config-driven depreciation model
    """

    if age_years is None:
        return 0.0

    age = min(age_years, Config.MAX_AGE_CAP)

    if Config.DEPRECIATION_MODE == "linear":
        rate = Config.DEFAULT_DEPRECIATION_RATE * age
        return min(rate, 0.95)

    return 0.0


def value_assets(assets: list[Asset]) -> dict:
    """
    Compute fair value + insurance value dynamically
    """

    results = []
    total_replacement = 0
    total_fair = 0

    for asset in assets:

        replacement = asset.replacement_cost or 0

        depreciation = compute_depreciation(
            asset.age_years,
            asset.asset_type
        )

        fair_value = replacement * (1 - depreciation) * Config.FAIR_VALUE_ADJUSTMENT
        insurance_value = replacement * Config.INSURANCE_MULTIPLIER

        asset.depreciation_rate = round(depreciation, 3)
        asset.fair_value = round(fair_value, 2)
        asset.insurance_value = round(insurance_value, 2)

        results.append(asset)

        total_replacement += replacement
        total_fair += fair_value

    return {
        "assets": results,
        "summary": {
            "total_replacement_cost": total_replacement,
            "total_fair_value": round(total_fair, 2)
        }
    }