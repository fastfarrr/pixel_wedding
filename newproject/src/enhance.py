from PIL import Image, ImageEnhance
import os

# Get the current script directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Build full path to your image
img_path = os.path.join(BASE_DIR, "assets", "img", "slider3.JPG")

# Open the image
img = Image.open(img_path)

# Enhance brightness, contrast, sharpness
enhancer = ImageEnhance.Brightness(img)
img = enhancer.enhance(1.2)

enhancer = ImageEnhance.Contrast(img)
img = enhancer.enhance(1.3)

enhancer = ImageEnhance.Sharpness(img)
img = enhancer.enhance(1.5)

# Save enhanced version in same folder
output_path = os.path.join(BASE_DIR, "assets", "img", "slider3_enhanced.JPG")
img.save(output_path)

print("Enhanced image saved at:", output_path)
