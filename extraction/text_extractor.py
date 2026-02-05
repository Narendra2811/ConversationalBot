import pdfplumber
import os
import re


def extract_structured_text(pdf_path):

    pdf_name = os.path.basename(pdf_path)
    structured_data = []

    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):

            text = page.extract_text()

            if not text:
                continue

            # Better cleaning (professional way)
            clean_text = re.sub(r"\s+", " ", text).strip()

            structured_data.append(
                {
                    "page_id": f"{pdf_name}_page_{page_num}",
                    "pdf_name": pdf_name,
                    "page": page_num,
                    "content": clean_text,
                    "type": "text",
                    "source": pdf_path,
                }
            )

    return structured_data
