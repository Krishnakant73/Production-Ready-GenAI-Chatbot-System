import fitz  # PyMuPDF
from utils.logger import get_logger


# Logger Setup

logger = get_logger(__name__)


def extract_text_from_pdf(uploaded_file):
    """
    Extracts text from an uploaded PDF resume.

    Args:
        uploaded_file: Streamlit uploaded PDF file object

    Returns:
        str: Extracted text from PDF
    """

    try:
        logger.info("Starting PDF text extraction")

        # Read uploaded file into memory
        pdf_bytes = uploaded_file.read()

        # Open PDF from bytes
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")

        extracted_text = []

        for page_num, page in enumerate(doc, start=1):
            try:
                page_text = page.get_text("text")
                if page_text.strip():
                    extracted_text.append(page_text)
                else:
                    logger.warning(f"No readable text found on page {page_num}")
            except Exception as page_error:
                logger.warning(f"Failed to extract text from page {page_num}: {str(page_error)}")

        doc.close()

        final_text = "\n".join(extracted_text).strip()

        if not final_text:
            logger.warning("PDF text extraction completed, but no text was found")
            return ""

        logger.info("PDF text extraction completed successfully")
        return final_text

    except Exception as e:
        logger.error(f"PDF extraction failed: {str(e)}")
        raise ValueError("Unable to read or extract text from the uploaded PDF.")