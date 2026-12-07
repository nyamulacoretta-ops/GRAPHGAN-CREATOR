import numpy as np
from scipy.ndimage import generic_filter
from skimage.color import rgb2lab, deltaE_cie76

def remove_specks(matrix: np.ndarray, min_cluster_size: int = 2) -> np.ndarray:
    """
    Remove single-pixel specks by replacing them with the most common neighbor color.
    
    Args:
        matrix: The 2D array of color indices.
        min_cluster_size: The minimum number of connected pixels to keep a cluster.
        
    Returns:
        A cleaned 2D array of color indices.
    """
    h, w = matrix.shape
    cleaned_matrix = matrix.copy()
    
    # Pad the matrix to handle edges easily (using 'edge' mode to avoid introducing new colors)
    padded = np.pad(matrix, pad_width=1, mode='edge')
    
    for i in range(1, h + 1):
        for j in range(1, w + 1):
            center_val = padded[i, j]
            # Get 3x3 neighborhood
            neighborhood = padded[i-1:i+2, j-1:j+2]
            
            # Count occurrences of each color in the neighborhood
            unique, counts = np.unique(neighborhood, return_counts=True)
            
            # Find the most common color
            most_common_idx = np.argmax(counts)
            most_common = unique[most_common_idx]
            
            # If the center is not the most common, and it's a "speck" (only 1 occurrence in its immediate area)
            # We check if the center value appears only once in the 3x3 grid
            center_count = counts[list(unique).index(center_val)]
            
            if center_val != most_common and center_count == 1:
                cleaned_matrix[i-1, j-1] = most_common
                
    return cleaned_matrix

def merge_near_colors(palette: list, threshold: float = 5.0) -> tuple[list, dict]:
    """
    Merge colors in the palette that are very close in Lab space.
    
    Args:
        palette: List of RGB tuples.
        threshold: Maximum Euclidean distance in Lab space (deltaE) to consider colors "near".
                   Default 5.0 is very strict (only near-duplicates).
        
    Returns:
        A tuple containing:
        - new_palette: The reduced list of RGB tuples.
        - mapping: A dictionary mapping old color indices to new color indices.
    """
    if not palette:
        return [], {}

    # Convert palette to Lab
    palette_array = np.array(palette, dtype=np.uint8).reshape(-1, 1, 3)
    palette_lab = rgb2lab(palette_array / 255.0).reshape(-1, 3)
    
    n_colors = len(palette)
    mapping = {i: i for i in range(n_colors)}
    merged_indices = set()
    
    for i in range(n_colors):
        if i in merged_indices:
            continue
        for j in range(i + 1, n_colors):
            if j in merged_indices:
                continue
            
            # Calculate color difference (deltaE)
            diff = deltaE_cie76(palette_lab[i], palette_lab[j])
            
            if diff < threshold:
                # Merge j into i
                mapping[j] = i
                merged_indices.add(j)
                
    # Build new palette and update mapping
    new_palette = []
    final_mapping = {}
    old_to_new = {}
    
    for i in range(n_colors):
        if i not in merged_indices:
            old_to_new[i] = len(new_palette)
            new_palette.append(palette[i])
            
    # Update the mapping to point to the new indices
    for old_idx, rep_idx in mapping.items():
        final_mapping[old_idx] = old_to_new[rep_idx]
        
    return new_palette, final_mapping