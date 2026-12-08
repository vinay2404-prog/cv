"""Practical 4 - Histogram processing and equalization."""
import cv2
import matplotlib.pyplot as plt

img = cv2.imread("tree.jpg", cv2.IMREAD_GRAYSCALE)
if img is None:
    raise FileNotFoundError("Place tree.jpg in this folder.")
equalized = cv2.equalizeHist(img)

plt.figure(figsize=(10, 8))
plt.subplot(2, 2, 1)
plt.title("Original Image")
plt.imshow(img, cmap="gray")
plt.axis("off")
plt.subplot(2, 2, 2)
plt.title("Equalized Image")
plt.imshow(equalized, cmap="gray")
plt.axis("off")
plt.subplot(2, 2, 3)
plt.title("Original Histogram")
plt.hist(img.ravel(), bins=256, range=[0, 256], color="blue")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")
plt.subplot(2, 2, 4)
plt.title("Equalized Histogram")
plt.hist(equalized.ravel(), bins=256, range=[0, 256], color="green")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()
