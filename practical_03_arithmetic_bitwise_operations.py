"""Practical 3 - Arithmetic and bitwise image operations."""
import cv2
import matplotlib.pyplot as plt

def read_pair():
    img1 = cv2.imread("tree.jpg")
    img2 = cv2.imread("apple.jpg")
    if img1 is None or img2 is None:
        raise FileNotFoundError("Place tree.jpg and apple.jpg in this folder.")
    img2 = cv2.resize(img2, img1.shape[1::-1])
    return img1, img2

def show(image, title):
    plt.figure(figsize=(5, 5))
    plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.title(title)
    plt.axis("off")
    plt.show()

img1, img2 = read_pair()
show(cv2.add(img1, img2), "Merged Image (Addition)")
show(cv2.subtract(img1, img2), "Subtracted Image")
show(cv2.multiply(img1, 2), "Multiply Arithmetic Operation")

division = cv2.divide(img1, img2)
show(cv2.multiply(division, 100), "Division")

size = (800, 800)
a = cv2.resize(img1, size)
b = cv2.resize(img2, size)
show(cv2.bitwise_and(a, b), "Bitwise AND")
show(cv2.bitwise_or(a, b), "Bitwise OR")
show(cv2.bitwise_xor(a, b), "Bitwise XOR")
show(cv2.bitwise_not(img1), "Bitwise NOT")
