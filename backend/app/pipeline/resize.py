from PIL import Image

def resize_to_grid(img: Image.Image, width: int, height: int) -> Image.Image:
    """
    Resize an image to the target grid dimensions using area-averaging.
    
    Args:
        img: The source PIL Image.
        width: Target grid width in pixels/stitches.
        height: Target grid height in pixels/stitches.
        
    Returns:
        A resized PIL Image.
    """
    # Use LANCZOS for high-quality downsampling (area-averaging effect)
    resized_img = img.resize((width, height), Image.LANCZOS)
    return resized_img