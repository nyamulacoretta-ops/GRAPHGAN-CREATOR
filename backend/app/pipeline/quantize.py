import numpy as np
from sklearn.cluster import KMeans
from skimage.color import rgb2lab, lab2rgb

def reduce_colors(img_array: np.ndarray, n_colors: int) -> tuple[np.ndarray, list]:
    """
    Reduce the number of colors in an image using k-means clustering in Lab space.
    
    Args:
        img_array: A NumPy array of the image (H, W, 3) in RGB format, values 0-255.
        n_colors: The target number of colors (2-12).
        
    Returns:
        A tuple containing:
        - matrix: A 2D NumPy array of color indices (H, W).
        - palette: A list of RGB tuples [(r, g, b), ...] representing the yarn colors.
    """
    # 1. Convert RGB to Lab
    # skimage expects floats in [0, 1] for rgb2lab
    img_float = img_array.astype(np.float64) / 255.0
    lab_img = rgb2lab(img_float)
    
    # 2. Reshape to a list of pixels
    h, w, _ = lab_img.shape
    pixels = lab_img.reshape(-1, 3)
    
    # 3. Run K-Means
    kmeans = KMeans(n_clusters=n_colors, random_state=42, n_init=1)
    labels = kmeans.fit_predict(pixels)
    
    # 4. Get the cluster centers (in Lab) and convert back to RGB
    centers_lab = kmeans.cluster_centers_
    centers_rgb = lab2rgb(centers_lab.reshape(1, -1, 3)).reshape(-1, 3)
    
    # Convert back to 0-255 integers for the palette
    palette = [tuple(np.round(c * 255).astype(int)) for c in centers_rgb]
    
    # 5. Create the matrix of indices
    matrix = labels.reshape(h, w)
    
    return matrix, palette