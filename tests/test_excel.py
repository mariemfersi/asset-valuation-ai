import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.ingestion.excel_reader import read_excel

def test_excel():
    file_path = "data/sample.xlsx"

    result = read_excel(file_path)
    print("Result:", result)

    assert result["status"] == "success"
    assert "records" in result
    assert isinstance(result["records"], list)

    print("\n✅ Excel Test Passed")
    print("Records:", result["count"])


if __name__ == "__main__":
    test_excel()