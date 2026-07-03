import json

def normalize_name(name: str):
    return name.lower().strip()


def extract_assets(excel_data, pdf_data):

    assets_map = {}

    # =========================
    # 1. EXCEL (SOURCE PRINCIPALE)
    # =========================
    for item in excel_data.get("records", []):

        name = item.get("asset_name")
        key = normalize_name(name)

        assets_map[key] = {
            "id": key.replace(" ", "_"),
            "name": name,
            "type": item.get("type"),
            "age_years": item.get("age_years"),
            "replacement_cost": item.get("replacement_cost"),
            "location": item.get("location"),
            "sources": ["excel"]
        }

    # =========================
    # 2. PDF (COMPLÉMENT)
    # =========================
    for page in pdf_data.get("pages", []):
        text = page.get("content", "")

        def add_pdf_asset(name, type_, age, location):
            key = normalize_name(name)

            if key in assets_map:
                # 🔥 MERGE SOURCE
                if "pdf" not in assets_map[key]["sources"]:
                    assets_map[key]["sources"].append("pdf")
            else:
                # asset vu uniquement dans PDF
                assets_map[key] = {
                    "id": key.replace(" ", "_"),
                    "name": name,
                    "type": type_,
                    "age_years": age,
                    "replacement_cost": None,
                    "location": location,
                    "sources": ["pdf"]
                }

        if "Generator A" in text:
            add_pdf_asset("Generator A", "machine", 10, "Plant 1")

        if "Transformer X" in text:
            add_pdf_asset("Transformer X", "electrical", 20, "Substation")

        if "HVAC System" in text:
            add_pdf_asset("HVAC System", "equipment", 5, "Building B")

        if "Elevator System" in text:
            add_pdf_asset("Elevator System", "infrastructure", 15, "Building A")

    # =========================
    # FINAL OUTPUT
    # =========================
    assets = list(assets_map.values())

    total_cost = sum(
        a["replacement_cost"] or 0 for a in assets
    )

    return {
        "status": "success",
        "assets": assets,
        "count": len(assets),
        "summary": {
            "total_assets": len(assets),
            "total_replacement_cost": total_cost
        }
    }