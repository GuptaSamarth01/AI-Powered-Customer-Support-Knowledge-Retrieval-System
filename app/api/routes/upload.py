from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import uuid

from app.core.logging_config import logger
from app.services.embedding_service import generate_embeddings
from app.services.vector_service import save_to_vector_store
# Temperory Import
from app.services.pdf_service import extract_text_from_pdf
from app.services.chunking_service import chunk_text
# Temperory Import
router = APIRouter()

UPLOAD_DIR = "uploads"

ALLOWED_EXTENSIONS = [".pdf"]
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)



@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    try:

        file_extension = os.path.splitext(file.filename)[1].lower()

        # Validate extension
        if file_extension not in ALLOWED_EXTENSIONS:
            logger.warning(f"Rejected file type: {file.filename}")

            raise HTTPException(
                status_code=400,
                detail="Only PDF files are allowed"
            )

        # Read content
        content = await file.read()



        # Validate size
        if len(content) > MAX_FILE_SIZE:
            logger.warning(f"File too large: {file.filename}")

            raise HTTPException(
                status_code=400,
                detail="File exceeds 10 MB limit"
            )

        # Generate unique filename
        unique_filename = f"{uuid.uuid4()}{file_extension}"

        file_path = os.path.join(
            UPLOAD_DIR,
            unique_filename
        )

        # Save file
        with open(file_path, "wb") as f:
            f.write(content)
        pages = extract_text_from_pdf(file_path)
        if pages:
            logger.info(
                f"First page preview: {pages[0]['text'][:500]}"
            )

        logger.info(f"Total extracted pages: {len(pages)}")
        logger.info(f"File uploaded successfully: {unique_filename}")
        
        
        chunks = chunk_text(pages)

        logger.info(
            f"Total chunks created: {len(chunks)}"
        )
        embeddings = generate_embeddings(chunks)

        logger.info(
            f"Embedding shape: {embeddings.shape}"
        )

        save_to_vector_store(
            embeddings,
            chunks
        )
        return {
            "message": "File uploaded successfully",
            "original_filename": file.filename,
            "stored_filename": unique_filename,
            "size_in_bytes": len(content),
            "pages_extracted": len(pages),
            "chunks_created": len(chunks),
            "embedding_dimension": embeddings.shape[1]
        }

    except HTTPException as http_error:
        raise http_error

    except Exception as e:

        logger.error(f"Unexpected upload failure: {str(e)}")

        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )