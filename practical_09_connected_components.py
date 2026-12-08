"""Practical 9 - Connected component analysis."""
import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("coins.jpg")
if img is None:
    raise FileNotFoundError("Place coins.jpg in this folder.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (7, 7), 0)
threshold = cv2.threshold(
    blurred, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
)[1]
num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(
    threshold, connectivity=4
)
output = np.zeros(gray.shape, dtype="uint8")
print(f"Total components found: {num_labels - 1}\n")
for i in range(1, num_labels):
    area = stats[i, cv2.CC_STAT_AREA]
    print(f"Component {i}: Area = {area}")
    if area > 5000:
        mask = (labels == i).astype("uint8") * 255
        output = cv2.bitwise_or(output, mask)

fig, axs = plt.subplots(1, 3, figsize=(15, 5))
axs[0].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
axs[0].set_title("Original")
axs[1].imshow(threshold, cmap="gray")
axs[1].set_title("Thresholded")
axs[2].imshow(output, cmap="gray")
axs[2].set_title("Filtered Components")
for ax in axs:
    ax.axis("off")
plt.tight_layout()
plt.show()
