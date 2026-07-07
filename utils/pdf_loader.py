import os
import fitz  # PyMuPDF
from pathlib import Path

def extract_text_from_pdf(pdf_path: str) -> str:
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    if Path(pdf_path).suffix.lower() != ".pdf":
        raise ValueError(f"Invalid file type. Expected a .pdf file, got: {pdf_path}")

    extracted_text_chunks = []

    try:
        # Using context manager to ensure the PDF is closed properly after processing
        with fitz.open(pdf_path) as pdf_doc:
            if pdf_doc.page_count == 0:
                raise ValueError(f"The PDF file is empty (0 pages): {pdf_path}")

            for page_num in range(pdf_doc.page_count):
                page = pdf_doc.load_page(page_num)
                page_text = page.get_text()
                if page_text:
                    extracted_text_chunks.append(page_text)
                    
    except Exception as e:
        if isinstance(e, (FileNotFoundError, ValueError)):
            raise e
        raise RuntimeError(f"Failed to process and extract text from PDF. Details: {e}")

    full_text = "\n".join(extracted_text_chunks).strip()

    if not full_text:
        raise ValueError(f"No valid text could be extracted from the PDF: {pdf_path}")

    return full_text
