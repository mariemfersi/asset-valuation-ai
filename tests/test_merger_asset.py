import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.ai.merger import merge_assets

print("🚀 MERGER ASSET TEST\n")

excel_assets = [
    {
        "asset_name": "Generator A",
        "type": "machine",
        "age_years": 10,
        "replacement_cost": 500000,
        "location": "Building A"
    }
]

pdf_assets = [
    {
        "name": "Generator A",
        "location": "Building A",
        "age_years": 10
    }
]

merged = merge_assets(excel_assets, pdf_assets)

asset = merged[0]

print(type(asset))
print(asset)

print("\nAs dict:")
print(asset.to_dict())

print("\n✅ TEST OK")