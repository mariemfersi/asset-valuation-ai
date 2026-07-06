import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.ai.merger import merge_assets
from app.valuation.calculator import value_assets

print("🚀 TEST VALUATION V2\n")

excel = [
    {
        "asset_name": "Generator A",
        "type": "machine",
        "age_years": 10,
        "replacement_cost": 500000,
        "location": "Building A"
    }
]

pdf = [
    {
        "name": "Generator A",
        "age_years": 10,
        "location": "Building A"
    }
]

assets = merge_assets(excel, pdf)

result = value_assets(assets)

for a in result["assets"]:
    print(a)

print("\nSUMMARY:")
print(result["summary"])