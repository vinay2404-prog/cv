"""Practical 5 - Low-pass and high-pass filtering."""
import cv2
from matplotlib import pyplot as plt

img = cv2.imread("tree.jpg")
if img is None:
    raise FileNotFoundError("Place tree.jpg in this folder.")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
blur = cv2.blur(img_rgb, (55, 55))

plt.figure(figsize=(10, 5))
plt.subplot(121)
plt.imshow(img_rgb)
plt.title("Original")
plt.axis("off")
plt.subplot(122)
plt.imshow(blur)
plt.title("Blurred")
plt.axis("off")
plt.show()

img = cv2.resize(img, (500, 450), interpolation=cv2.INTER_CUBIC)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
laplacian_64 = cv2.Laplacian(gray, cv2.CV_64F)
sobelx_64 = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=5)
sobely_64 = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=5)
abs_sobelx = cv2.convertScaleAbs(sobelx_64)
abs_sobely = cv2.convertScaleAbs(sobely_64)
sobel_combined = cv2.addWeighted(abs_sobelx, 0.5, abs_sobely, 0.5, 0)
laplacian = cv2.convertScaleAbs(laplacian_64)

plt.figure(figsize=(10, 8))
for i, (image, title) in enumerate([
    (laplacian, "Laplacian"), (abs_sobelx, "SobelX"),
    (abs_sobely, "SobelY"), (sobel_combined, "Combined Sobel")
], 1):
    plt.subplot(2, 2, i)
    plt.imshow(image, cmap="gray")
    plt.title(title)
    plt.axis("off")
plt.tight_layout()
plt.show()
