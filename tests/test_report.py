import sys 
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.ingestion.excel_reader import read_excel
from app.ingestion.pdf_reader import read_pdf

from app.ai.Ollama_extractor import extract_assets_with_ollama
from app.ai.merger import merge_assets

from app.valuation.calculator import value_assets

from app.report.generator import (
    generate_report,
    save_report
)


def test_report():

    excel = read_excel("data/sample.xlsx")

    pdf = read_pdf("data/sample.pdf")

    text = "\n".join(page["content"] for page in pdf["pages"])

    llm = extract_assets_with_ollama(text)

    merged = merge_assets(
        excel["records"],
        llm["assets"]
    )

    valuation = value_assets(merged)

    report = generate_report(valuation)

    path = save_report(report)

    print(report)

    print("\n✅ Report saved to:", path)


if __name__ == "__main__":
    test_report()