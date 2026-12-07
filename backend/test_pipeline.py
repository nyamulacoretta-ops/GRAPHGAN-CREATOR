import sys
sys.path.append('.') # Allow imports from the current directory

from app.pipeline import load_and_clean, resize_to_grid

# You will need a test image named 'test.jpg' in the backend folder
try:
    with open('test.jpg', 'rb') as f:
        data = f.read()
    
    print("1. Loading and cleaning...")
    img = load_and_clean(data)
    print(f"   Loaded image size: {img.size}, Mode: {img.mode}")

    print("2. Resizing to 50x50 grid...")
    small_img = resize_to_grid(img, 50, 50)
    print(f"   Resized image size: {small_img.size}")
    
    print("Success! Pipeline stages 1 and 2 are working.")

except FileNotFoundError:
    print("Error: Please place a 'test.jpg' file in the backend folder to run this test.")
except Exception as e:
    print(f"Error during pipeline test: {e}")