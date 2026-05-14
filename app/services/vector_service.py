import faiss
import numpy as np
import pickle
import os

from app.core.logging_config import logger


VECTOR_STORE_DIR = "vector_store"

if not os.path.exists(VECTOR_STORE_DIR):
    os.makedirs(VECTOR_STORE_DIR)


def save_to_vector_store(
    embeddings,
    chunks
):

    try:

        dimension = embeddings.shape[1]

        index = faiss.IndexFlatL2(dimension)

        embeddings_np = np.array(
            embeddings,
            dtype=np.float32
        )

        index.add(embeddings_np)

        faiss.write_index(
            index,
            f"{VECTOR_STORE_DIR}/faiss_index.bin"
        )

        with open(
            f"{VECTOR_STORE_DIR}/chunks.pkl",
            "wb"
        ) as f:

            pickle.dump(chunks, f)

        logger.info(
            f"Stored {len(chunks)} vectors in FAISS"
        )

    except Exception as e:

        logger.error(
            f"Vector storage failed: {str(e)}"
        )

        raise Exception(
            "Failed to save vector store"
        )