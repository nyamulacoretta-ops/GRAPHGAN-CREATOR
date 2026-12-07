from PIL import Image, ImageOps
import io

def load_and_clean(image_data: bytes) -> Image.Image:
    """
    Load an image from bytes, validate it, fix rotation, and flatten transparency.
    
    Args:
        image_data: Raw bytes of the image file.
        
    Returns:
        A clean, RGB PIL Image.
        
    Raises:
        ValueError: If the file is not a valid image.
    """
    try:
        img = Image.open(io.BytesIO(image_data))
    except Exception as e:
        raise ValueError(f"Invalid image file: {e}")

    # Fix phone-photo rotation
    img = ImageOps.exif_transpose(img)

    # Flatten transparency onto white background
    if img.mode == 'RGBA':
        background = Image.new('RGB', img.size, (255, 255, 255))
        background.paste(img, mask=img.split()[3]) # 3 is the alpha channel
        img = background
    elif img.mode != 'RGB':
        img = img.convert('RGB')

    return img