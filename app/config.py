import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # LLM
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")

    # depreciation rules
    DEPRECIATION_MODE = os.getenv("DEPRECIATION_MODE", "linear")
    MAX_AGE_CAP = int(os.getenv("MAX_AGE_CAP", 30))
    DEFAULT_DEPRECIATION_RATE = float(os.getenv("DEFAULT_DEPRECIATION_RATE", 0.05))

    # valuation tuning
    INSURANCE_MULTIPLIER = float(os.getenv("INSURANCE_MULTIPLIER", 1.0))
    FAIR_VALUE_ADJUSTMENT = float(os.getenv("FAIR_VALUE_ADJUSTMENT", 0.85))

    # system
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
