import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.market.dvf_loader import DVFLoader
from app.market.dvf_engine import DVFEngine
from app.core.config import Config


def test():

    print("🚀 DVF ENGINE V2 TEST")

    loader = DVFLoader("data/dvf_2025.csv")
    loader.load()
    loader.clean()
    df = loader.build_transactions()

    engine = DVFEngine(df, Config)

    asset = {
        "type": "Maison",
        "city": "PARIS",
        "surface": 100
    }

    result = engine.estimate(asset)

    print("\n💰 RESULT:")
    print(result)

    assert result["estimated_value"] is not None

    print("\n✅ V2 OK")


if __name__ == "__main__":
    test()