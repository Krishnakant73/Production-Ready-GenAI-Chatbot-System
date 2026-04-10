from PIL import Image
from io import BytesIO
from utils.logger import get_logger


# Logger Setup

logger = get_logger(__name__)


def read_image(uploaded_file):
    """
    Reads an uploaded image file and returns image bytes
    suitable for Gemini multimodal input.

    Supported formats:
    - PNG
    - JPG
    - JPEG
    """

    try:
        logger.info("Reading uploaded image file")

        # Open image using Pillow
        image = Image.open(uploaded_file)

        # Convert image to RGB if needed
        if image.mode != "RGB":
            image = image.convert("RGB")

        # Save into memory buffer as JPEG
        buffer = BytesIO()
        image.save(buffer, format="JPEG")
        image_bytes = buffer.getvalue()

        logger.info("Image processed successfully")
        return image_bytes

    except Exception as e:
        logger.error(f"Failed to read image: {str(e)}")
        raise ValueError("Invalid or unsupported image file uploaded.")