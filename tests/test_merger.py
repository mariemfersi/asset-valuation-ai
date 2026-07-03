import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.ingestion.excel_reader import read_excel
from app.ingestion.pdf_reader import read_pdf

from app.ai.Ollama_extractor import extract_assets_with_ollama
from app.ai.merger import merge_assets


def test_merger():

    print("📄 Reading Excel...")
    excel = read_excel("data/sample.xlsx")

    print("📄 Reading PDF...")
    pdf = read_pdf("data/sample.pdf")

    text = "\n".join(page["content"] for page in pdf["pages"])

    print("🤖 Extracting with Ollama...")
    llm = extract_assets_with_ollama(text)

    print("\n🔀 Merging...\n")

    merged = merge_assets(
        excel["records"],
        llm["assets"]
    )

    print(f"Merged assets: {len(merged)}\n")

    for asset in merged:
        print(asset)


if __name__ == "__main__":
    test_merger()