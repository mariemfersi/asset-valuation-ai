import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.ingestion.pdf_reader import read_pdf

def test_pdf():
    file_path = "data/sample.pdf"

    result = read_pdf(file_path)

    assert result["status"] == "success"
    assert "pages" in result
    assert isinstance(result["pages"], list)

    print("\n✅ PDF Test Passed")
    print("Pages:", result["count"])


if __name__ == "__main__":
    test_pdf()