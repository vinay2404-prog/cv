"""Practical 7 - Morphological operations."""
import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("landscape.jpg", cv2.IMREAD_GRAYSCALE)
if img is None:
    raise FileNotFoundError("Place landscape.jpg in this folder.")
_, binary = cv2.threshold(
    img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU
)
kernel = np.ones((5, 5), np.uint8)
invert = cv2.bitwise_not(binary)

erosion = cv2.erode(invert, kernel, iterations=1)
dilation = cv2.dilate(invert, kernel, iterations=1)
opening = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel, iterations=1)
closing = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel, iterations=1)
invert_gradient = cv2.morphologyEx(invert, cv2.MORPH_GRADIENT, kernel)
tophat = cv2.morphologyEx(binary, cv2.MORPH_TOPHAT, kernel)
blackhat = cv2.morphologyEx(invert, cv2.MORPH_BLACKHAT, kernel)

titles = ["Original", "Erosion", "Dilation", "Opening", "Closing",
          "Invert Gradient", "Top Hat", "Invert Black Hat"]
images = [img, erosion, dilation, opening, closing,
          invert_gradient, tophat, blackhat]
plt.figure(figsize=(15, 8))
for i, (image, title) in enumerate(zip(images, titles), 1):
    plt.subplot(2, 4, i)
    plt.imshow(image, cmap="gray")
    plt.title(title)
    plt.axis("off")
plt.tight_layout()
plt.show()
