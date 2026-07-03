import pdfplumber

def read_pdf(file_path: str):
    """
    Extrait le texte d'un PDF page par page.
    """

    try:
        text_pages = []

        with pdfplumber.open(file_path) as pdf:
            for i, page in enumerate(pdf.pages):
                text = page.extract_text()

                text_pages.append({
                    "page": i + 1,
                    "content": text if text else ""
                })

        return {
            "status": "success",
            "type": "pdf",
            "pages": text_pages,
            "count": len(text_pages)
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
