from pypdf import PdfReader

from app.core.logging_config import logger


def extract_text_from_pdf(file_path: str):

    try:

        reader = PdfReader(file_path)

        extracted_pages = []

        for page_number, page in enumerate(reader.pages):

            text = page.extract_text()

            if text:

                extracted_pages.append({
                    "page_number": page_number + 1,
                    "text": text
                })

        logger.info(
            f"Extracted text from {len(extracted_pages)} pages"
        )

        return extracted_pages

    except Exception as e:

        logger.error(
            f"PDF extraction failed: {str(e)}"
        )

        raise Exception("Failed to extract PDF text")