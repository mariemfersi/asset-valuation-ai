# app/config.py

import os
from dotenv import load_dotenv

load_dotenv()


class Config:

    # -------------------
    # LLM
    # -------------------
    OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")

    # -------------------
    # PIPELINE FLAGS
    # -------------------
    USE_LLM = os.getenv("USE_LLM", "true").lower() == "true"
    USE_DVF = os.getenv("USE_DVF", "true").lower() == "true"

    # -------------------
    # DVF FILTERS
    # -------------------
    DVF_MIN_PRICE = float(os.getenv("DVF_MIN_PRICE", 10000))
    DVF_MIN_SURFACE = float(os.getenv("DVF_MIN_SURFACE", 5))
    DVF_OUTLIER_MIN = float(os.getenv("DVF_OUTLIER_MIN", 300))
    DVF_OUTLIER_MAX = float(os.getenv("DVF_OUTLIER_MAX", 50000))

    # -------------------
    # VALUATION
    # -------------------
    DEPRECIATION_RATES = {
        "machine": 0.05,
        "equipment": 0.07,
        "infrastructure": 0.03,
        "electrical": 0.06
    }

    DEFAULT_LIFESPAN = {
        "machine": 20,
        "equipment": 15,
        "infrastructure": 40,
        "electrical": 25
    }

    # -------------------
    # DVF MATCHING
    # -------------------
    COMPARABLES_LIMIT = int(os.getenv("COMPARABLES_LIMIT", 10))
    SURFACE_TOLERANCE = float(os.getenv("SURFACE_TOLERANCE", 0.2))

    # -------------------
    # PIPELINE STEPS
    # -------------------
    PIPELINE_STEPS = ["extract", "merge", "value", "report"]

    # -------------------
    # VALUATION ENGINE SETTINGS
    # -------------------

    # max age used in depreciation cap
    MAX_AGE_CAP = int(os.getenv("MAX_AGE_CAP", 50))

    # depreciation mode: "linear" (for now)
    DEPRECIATION_MODE = os.getenv("DEPRECIATION_MODE", "linear")

    # base depreciation multiplier per year (used in linear mode)
    DEFAULT_DEPRECIATION_RATE = float(os.getenv("DEFAULT_DEPRECIATION_RATE", 0.02))

    # adjustment factor for fair value (market realism correction)
    FAIR_VALUE_ADJUSTMENT = float(os.getenv("FAIR_VALUE_ADJUSTMENT", 1.0))

    # insurance multiplier (usually = replacement cost or slightly above)
    INSURANCE_MULTIPLIER = float(os.getenv("INSURANCE_MULTIPLIER", 1.0))