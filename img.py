import cv2

cam = cv2.VideoCapture(0)

if not cam.isOpened():
    print("Could not open webcam")
    exit()

cv2.namedWindow("test")

ret, frame = cam.read()

if ret:
    cv2.imwrite("camera.png", frame)
else:
    print("Failed to capture image")

cam.release()
cv2.destroyAllWindows()