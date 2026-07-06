import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.models.asset import Asset


def main():

    print("🚀 ASSET MODEL TEST")

    asset = Asset(
        name="Generator A",
        asset_type="machine",
        age_years=10,
        location="Building A",
        replacement_cost=500000,
    )

    print("\n📦 Asset object:")
    print(asset)

    d = asset.to_dict()

    print("\n📄 As dict:")
    print(d)

    asset2 = Asset.from_dict(d)

    print("\n🔁 Recreated asset:")
    print(asset2)

    assert asset.name == asset2.name
    assert asset.asset_type == asset2.asset_type
    assert asset.replacement_cost == asset2.replacement_cost

    print("\n✅ ASSET MODEL OK")


if __name__ == "__main__":
    main()