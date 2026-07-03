import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.ingestion.excel_reader import read_excel
from app.ingestion.pdf_reader import read_pdf
from app.ai.extractor import extract_assets

def test_extractor():

    print("\n🚀 START TEST EXTRACTOR")

    excel_data = read_excel("data/sample.xlsx")
    print("Excel loaded:", excel_data["count"])

    pdf_data = read_pdf("data/sample.pdf")
    print("PDF loaded:", pdf_data["count"])

    result = extract_assets(excel_data, pdf_data)

    print("\n📦 RESULT:")
    print("Status:", result["status"])
    print("Assets count:", result["count"])

    for a in result["assets"]:
        print("-", a)

    assert result["count"] == 4

    print("\n✅ TEST PASSED")


if __name__ == "__main__":
    test_extractor()