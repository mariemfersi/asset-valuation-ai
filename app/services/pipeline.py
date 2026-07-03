from app.ingestion.excel_reader import read_excel
from app.ingestion.pdf_reader import read_pdf

from app.ai.Ollama_extractor import extract_assets_with_ollama
from app.ai.merger import merge_assets

from app.valuation.calculator import value_assets
from app.report.generator import generate_report, save_report

from app.utils.logger import setup_logger
from app.config import Config

logger = setup_logger()


def run_pipeline(excel_path: str, pdf_path: str, save_path="outputs/report.md"):
    """
    Production-ready pipeline with logging + error handling
    """

    try:
        logger.info("🚀 PIPELINE STARTED")

        # ---------------- Excel ----------------
        try:
            excel = read_excel(excel_path)
            logger.info(f"Excel loaded: {len(excel['records'])} assets")
        except Exception as e:
            logger.error(f"Excel failed: {e}")
            raise

        # ---------------- PDF ----------------
        try:
            pdf = read_pdf(pdf_path)
            logger.info(f"PDF loaded: {len(pdf['pages'])} pages")
        except Exception as e:
            logger.error(f"PDF failed: {e}")
            raise

        # ---------------- Text ----------------
        text = "\n".join(p["content"] for p in pdf["pages"])

        # ---------------- LLM ----------------
        try:
            llm_assets = extract_assets_with_ollama(text, model=Config.OLLAMA_MODEL)
            logger.info(f"LLM extracted: {len(llm_assets.get('assets', []))} assets")
        except Exception as e:
            logger.error(f"LLM extraction failed: {e}")
            raise

        # ---------------- Merge ----------------
        try:
            merged_assets = merge_assets(
                excel["records"],
                llm_assets["assets"]
            )
            logger.info(f"Merged assets: {len(merged_assets)}")
        except Exception as e:
            logger.error(f"Merge failed: {e}")
            raise

        # ---------------- Valuation ----------------
        try:
            valuation = value_assets(merged_assets)
            logger.info("Valuation completed")
        except Exception as e:
            logger.error(f"Valuation failed: {e}")
            raise

        # ---------------- Report ----------------
        try:
            report = generate_report(valuation)
            path = save_report(report, save_path)
            logger.info(f"Report saved: {path}")
        except Exception as e:
            logger.error(f"Report failed: {e}")
            raise

        logger.info("✅ PIPELINE COMPLETED SUCCESSFULLY")

        return {
            "status": "success",
            "valuation": valuation,
            "report_path": path
        }

    except Exception as e:
        logger.error(f"❌ PIPELINE FAILED: {e}")
        return {
            "status": "error",
            "message": str(e)
        }
