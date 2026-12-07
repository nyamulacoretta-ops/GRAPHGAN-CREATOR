import sys
import os
import numpy as np
sys.path.append('.') 

from app.pipeline import load_and_clean, resize_to_grid, reduce_colors, remove_specks, merge_near_colors
from PIL import Image

# Find any image file in the current directory
image_files = [f for f in os.listdir('.') if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]

if not image_files:
    print("Error: No image files found in the backend folder.")
else:
    filename = image_files[0]
    print(f"Using test image: {filename}")

    try:
        with open(filename, 'rb') as f:
            data = f.read()
        
        print("1. Loading and cleaning...")
        img = load_and_clean(data)
        print(f"   Loaded image size: {img.size}, Mode: {img.mode}")

        print("2. Resizing to 50x50 grid...")
        small_img = resize_to_grid(img, 50, 50)
        print(f"   Resized image size: {small_img.size}")
        
        print("3. Reducing colors to 5...")
        img_array = np.array(small_img)
        matrix, palette = reduce_colors(img_array, 5)
        
        print(f"   Initial Palette ({len(palette)} colors): {palette}")
        
        print("4. Cleaning up (removing specks and merging near colors)...")
        cleaned_matrix = remove_specks(matrix)
        new_palette, mapping = merge_near_colors(palette)
        
        print(f"   Final Palette ({len(new_palette)} colors): {new_palette}")
        print(f"   Mapping: {mapping}")
        
        # Save a visual representation of the final palette
        result_img = Image.new('RGB', (50, len(new_palette) * 10))
        for i, color in enumerate(new_palette):
            for y in range(i * 10, (i + 1) * 10):
                for x in range(50):
                    result_img.putpixel((x, y), color)
        result_img.save("final_palette_test.png")
        print("Success! Final palette saved as 'final_palette_test.png'")

    except Exception as e:
        print(f"Error during pipeline test: {e}")
        import traceback
        traceback.print_exc()