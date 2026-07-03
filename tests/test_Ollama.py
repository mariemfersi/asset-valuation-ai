import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.ingestion.pdf_reader import read_pdf
from app.ai.Ollama_extractor import extract_assets_with_ollama


def test_ollama():

    pdf = read_pdf("data/sample.pdf")

    text = "\n".join([p["content"] for p in pdf["pages"]])

    print("\n🚀 Sending to Ollama...\n")

    result = extract_assets_with_ollama(text)

    print("\n🤖 LLM RESULT:\n")
    print(result)


if __name__ == "__main__":
    test_ollama()