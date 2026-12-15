r"""Python Zero-to-Practice | A3 AI projects | Lesson 22: 22. Image Classification

Identify objects in uploaded images with a pre-trained vision model.

Run:  python A3_22_image_classification.py

Expected output:
    Example output:
    Egyptian cat: 62.3%
    tabby, tabby cat: 24.8%
    tiger cat: 9.1%
"""

# pip install transformers pillow torch
# transformers provides models that are already trained
from transformers import pipeline
from PIL import Image

# Create a ready-to-use image classifier
classifier = pipeline("image-classification")      # downloads a default pre-trained model once
# Open the picture to identify
image = Image.open("cat.jpg")                       # use any photo you have

# Print each guess with how confident the model is
for result in classifier(image, top_k=3):          # the 3 most likely categories
    print(f"{result['label']}: {result['score']:.1%}")
