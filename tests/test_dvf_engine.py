
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.market.dvf_loader import DVFLoader
from app.market.dvf_engine import DVFEngine
from app.core.config import Config


def test_engine():

    print("🚀 DVF ENGINE TEST")

    loader = DVFLoader("data/dvf_2025.csv")

    loader.load()
    loader.clean()
    df = loader.build_transactions()

    engine = DVFEngine(df, Config)

    asset = {
        "type": "Maison",
        "city": "ABBARETZ",
        "surface": 120
    }

    result = engine.estimate(asset)

    print("\n💰 RESULT:")
    print(result)

    assert "estimated_value" in result

    print("\n✅ ENGINE OK")


if __name__ == "__main__":
    test_engine()