import cv2
import numpy as np

def preprocess_image(image):
    """
    Preprocess an input image.

    Steps:
    1. Crop the sky and car hood.
    2. Resize image.
    3. Convert color space.
    4. Normalize pixel values.
    """

    # Crop unnecessary regions
    image = image[60:135, :, :]

    # Resize to NVIDIA input size
    image = cv2.resize(image, (200, 66))

    # Convert RGB to YUV
    image = cv2.cvtColor(image, cv2.COLOR_RGB2YUV)

    # Normalize pixel values
    image = image / 255.0

    return image