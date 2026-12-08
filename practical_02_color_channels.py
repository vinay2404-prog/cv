"""Practical 2 - Split and merge color channels."""
import cv2
import matplotlib.pyplot as plt

img = cv2.imread("tree.jpg")
if img is None:
    raise FileNotFoundError("Place tree.jpg in this folder.")

plt.subplot(1, 4, 1)
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.title("Original RGB")
blue, green, red = cv2.split(img)
plt.subplot(1, 4, 2)
plt.imshow(blue, cmap="gray")
plt.title("Blue Channel")
plt.subplot(1, 4, 3)
plt.imshow(green, cmap="gray")
plt.title("Green Channel")
plt.subplot(1, 4, 4)
plt.imshow(red, cmap="gray")
plt.title("Red Channel")
plt.tight_layout()
plt.show()

print("\nBlue, Green, Red Channel Merged Image")
merged = cv2.merge([blue, green, red])
plt.imshow(cv2.cvtColor(merged, cv2.COLOR_BGR2RGB))
plt.title("Merged Image")
plt.show()
