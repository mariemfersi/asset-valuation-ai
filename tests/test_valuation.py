import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.ingestion.excel_reader import read_excel
from app.ingestion.pdf_reader import read_pdf

from app.ai.Ollama_extractor import extract_assets_with_ollama
from app.ai.merger import merge_assets

from app.valuation.calculator import value_assets


def test_valuation():

    print("\n🚀 START VALUATION TEST")

    # -------------------------
    # Read Excel
    # -------------------------
    excel = read_excel("data/sample.xlsx")

    # -------------------------
    # Read PDF
    # -------------------------
    pdf = read_pdf("data/sample.pdf")

    text = "\n".join(page["content"] for page in pdf["pages"])

    # -------------------------
    # LLM Extraction
    # -------------------------
    llm = extract_assets_with_ollama(text)

    # -------------------------
    # Merge Excel + PDF
    # -------------------------
    merged_assets = merge_assets(
        excel["records"],
        llm["assets"]
    )

    print("\n📦 MERGED ASSETS\n")

    for asset in merged_assets:
        print(asset)

    # -------------------------
    # Valuation
    # -------------------------
    result = value_assets(merged_assets)

    print("\n💰 VALUATION RESULT\n")

    for asset in result["assets"]:
        print(asset)

    print("\n📊 SUMMARY")
    print(result["summary"])


if __name__ == "__main__":
    test_valuation()