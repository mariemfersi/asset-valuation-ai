import re

from app.models.asset import Asset


def normalize_name(name: str) -> str:
    """
    Normalize an asset name for matching.
    """
    return re.sub(r"[^a-z0-9]", "", name.lower())


def merge_assets(excel_assets, pdf_assets):
    """
    Merge structured Excel assets with LLM-extracted PDF assets.

    Returns:
        list[Asset]
    """

    merged = []

    # Index PDF assets by normalized name
    pdf_index = {}

    for asset in pdf_assets:
        key = normalize_name(asset["name"])
        pdf_index[key] = asset

    for excel in excel_assets:

        key = normalize_name(excel["asset_name"])

        pdf = pdf_index.get(key)

        asset = Asset(
            name=excel["asset_name"],
            asset_type=excel["type"],
            location=excel["location"],
            age_years=excel["age_years"],
            replacement_cost=excel["replacement_cost"],
            sources=["excel"]
        )

        if pdf:

            asset.sources.append("pdf")

            # Prefer PDF location if available
            if pdf.get("location"):
                asset.location = pdf["location"]

            # If Excel age is missing, use PDF age
            if asset.age_years is None:
                asset.age_years = pdf.get("age_years")

        merged.append(asset)

    return merged