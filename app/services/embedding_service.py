from sentence_transformers import SentenceTransformer

from app.core.logging_config import logger


model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def generate_embeddings(chunks):

    try:

        texts = [
            chunk["text"]
            for chunk in chunks
        ]

        embeddings = model.encode(
            texts,
            show_progress_bar=True
        )

        logger.info(
            f"Generated embeddings for {len(chunks)} chunks"
        )

        return embeddings

    except Exception as e:

        logger.error(
            f"Embedding generation failed: {str(e)}"
        )

        raise Exception(
            "Failed to generate embeddings"
        )