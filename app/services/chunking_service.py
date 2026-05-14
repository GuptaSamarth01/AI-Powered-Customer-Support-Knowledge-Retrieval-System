from app.core.logging_config import logger


def chunk_text(
    extracted_pages,
    chunk_size=500,
    overlap=100
):

    chunks = []

    for page in extracted_pages:

        page_text = page["text"]
        page_number = page["page_number"]

        start = 0

        while start < len(page_text):

            end = start + chunk_size

            chunk = page_text[start:end]

            chunks.append({
                "page_number": page_number,
                "text": chunk
            })

            start += chunk_size - overlap

    logger.info(
        f"Generated {len(chunks)} chunks"
    )

    return chunks