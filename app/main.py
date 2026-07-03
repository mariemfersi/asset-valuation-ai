import sys
import os


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.pipeline import run_pipeline


if __name__ == "__main__":

    result = run_pipeline(
        excel_path="data/sample.xlsx",
        pdf_path="data/sample.pdf"
    )

    print("\n✅ PIPELINE COMPLETED")
    print(result["report_path"])