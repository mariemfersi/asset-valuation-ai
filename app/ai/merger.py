import re


def normalize_name(name: str) -> str:
    """
    Normalize an asset name for matching.
    """
    return re.sub(r"[^a-z0-9]", "", name.lower())


def merge_assets(excel_assets, pdf_assets):
    """
    Merge structured Excel assets with LLM-extracted PDF assets.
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

        merged_asset = {
            "id": key,
            "name": excel["asset_name"],
            "type": excel["type"],
            "age_years": excel["age_years"],
            "replacement_cost": excel["replacement_cost"],
            "location": excel["location"],
            "sources": ["excel"]
        }

        if pdf:

            merged_asset["sources"].append("pdf")

            # Prefer PDF location if available
            if pdf.get("location"):
                merged_asset["location"] = pdf["location"]

            # If Excel age is missing, use PDF age
            if merged_asset["age_years"] is None:
                merged_asset["age_years"] = pdf.get("age_years")

        merged.append(merged_asset)

    return merged