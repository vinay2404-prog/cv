"""Practical 8.1 - Reading and displaying video frames."""
import cv2
import time

cap = cv2.VideoCapture("penguin.gif")
if not cap.isOpened():
    raise FileNotFoundError("Could not open penguin.gif.")
print("Video loaded successfully!")
while True:
    ret, frame = cap.read()
    if not ret:
        print("End of video reached.")
        break
    cv2.imshow("Video Frames", frame)
    if cv2.waitKey(100) & 0xFF == ord("q"):
        break
    time.sleep(0.01)
cap.release()
cv2.destroyAllWindows()
