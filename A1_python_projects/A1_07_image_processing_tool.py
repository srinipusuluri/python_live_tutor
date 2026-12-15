r"""Python Zero-to-Practice | A1 Python projects | Lesson 07: 07. Image Processing Tool

Resize, crop and apply filters to images. This example makes its own test
image, so you can run it right away; replace it with Image.open('photo.jpg')
to use your pictures.

Run:  python A1_07_image_processing_tool.py

Expected output:
    resized (200, 150)
    cropped (200, 150)
    blurred (400, 300)
    gray (400, 300)
"""

# PIL (the Pillow library) edits images
from PIL import Image, ImageFilter, ImageOps

# Make a plain blue picture to practice on
img = Image.new("RGB", (400, 300), "steelblue")      # or: Image.open("photo.jpg")

# Each entry is a different edit of the same picture
results = {
    "resized": img.resize((200, 150)),
    "cropped": img.crop((50, 50, 250, 200)),
    "blurred": img.filter(ImageFilter.GaussianBlur(4)),
    "gray": ImageOps.grayscale(img),
}
# Save every version and show its size
for name, picture in results.items():
    picture.save(f"{name}.png")
    print(name, picture.size)
