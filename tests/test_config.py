
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.config import Config


def test_config():
    print("🚀 CONFIG TEST")

    print("LLM MODEL:", Config.OLLAMA_MODEL)
    print("USE LLM:", Config.USE_LLM)
    print("DVF MIN PRICE:", Config.DVF_MIN_PRICE)
    print("DEPRECIATION MACHINE:", Config.DEPRECIATION_RATES["machine"])

    assert Config.OLLAMA_MODEL is not None
    assert isinstance(Config.USE_LLM, bool)

    print("✅ CONFIG OK")


if __name__ == "__main__":
    test_config()