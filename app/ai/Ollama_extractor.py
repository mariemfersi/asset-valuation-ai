import sys
import os
    
# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import requests
import json
import re

from app.config import Config

OLLAMA_URL = "http://localhost:11434/api/generate"


# ----------------------------
# SAFE JSON PARSER
# ----------------------------
def safe_parse_json(text: str):
    """
    Extract valid JSON from messy LLM output.
    """

    # 1. direct parse
    try:
        return json.loads(text)
    except:
        pass

    # 2. extract JSON block
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        try:
            return json.loads(match.group())
        except:
            pass

    return {
        "status": "error",
        "raw_output": text
    }


# ----------------------------
# MAIN FUNCTION
# ----------------------------
def extract_assets_with_ollama(text: str, model=None):
    """
    Extract structured assets using local Ollama LLM.
    """
    model = model or Config.OLLAMA_MODEL

    prompt = f"""
You are a strict JSON extraction engine for industrial asset management (IVS standards).

Extract ALL physical assets from the text.

IMPORTANT:
You MUST extract financial values when available.

FIELDS:
- name (string)
- type (machine, equipment, infrastructure, electrical)
- age_years (number or null)
- location (string or null)
- replacement_cost (number or null)

RULES:
- Return ONLY valid JSON
- NO explanations
- NO markdown
- NO extra text
- DO NOT invent assets
- If unknown, use null

ALLOWED TYPES ONLY:
machine, equipment, infrastructure, electrical

OUTPUT FORMAT:

{{
  "assets": [
    {{
      "name": "",
      "type": "",
      "age_years": null,
      "location": null,
      "replacement_cost": null
    }}
  ]
}}

TEXT:
{text}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    if response.status_code != 200:
        return {
            "status": "error",
            "message": "Ollama API failed",
            "details": response.text
        }

    result = response.json().get("response", "")

    return safe_parse_json(result)