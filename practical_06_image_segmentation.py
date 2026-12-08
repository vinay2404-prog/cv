"""Practical 6 - Image segmentation using Otsu thresholding and contours."""
import cv2
import matplotlib.pyplot as plt

img = cv2.imread("tree.jpg")
if img is None:
    raise FileNotFoundError("Place tree.jpg in this folder.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
plt.imshow(gray, cmap="gray")
plt.title("Grayscale Image")
plt.axis("off")
plt.show()

_, thresh = cv2.threshold(
    gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
)
contours, hierarchy = cv2.findContours(
    thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
)
cv2.drawContours(img, contours, -1, (0, 255, 0), 3)
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.title("Image with Detected Contours")
plt.axis("off")
plt.show()
