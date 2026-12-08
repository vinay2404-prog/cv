"""Practical 8.2 - Flipping and writing video frames."""
import cv2

capture = cv2.VideoCapture("penguin.gif")
if not capture.isOpened():
    raise FileNotFoundError("Could not open penguin.gif.")

frame_width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = capture.get(cv2.CAP_PROP_FPS)
print(f"Image frame width: {frame_width}")
print(f"Image frame height: {frame_height}")
print(f"Frame rate: {fps:.2f}")

fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter("output.mp4", fourcc, 20.0, (frame_width, frame_height))
last_frame = None
while True:
    ret, frame = capture.read()
    if not ret:
        print("End of video reached.")
        break
    flipped_frame = cv2.flip(frame, 0)
    out.write(flipped_frame)
    last_frame = flipped_frame

capture.release()
out.release()
cv2.destroyAllWindows()
if last_frame is not None:
    cv2.imshow("Flipped Frame", last_frame)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
print("Video processing complete. Output saved as 'output.mp4'.")
