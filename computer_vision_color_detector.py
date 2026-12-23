
import cv2

camera = cv2.VideoCapture(0)
while camera.isOpened():
    success, frame = camera.read()
    if not success:
        break
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower = (35, 80, 50)
    upper = (85, 255, 255)
    mask = cv2.inRange(hsv, lower, upper)
    print("Green pixels detected:", cv2.countNonZero(mask))
    cv2.imshow("Color Detection", mask)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
camera.release()
cv2.destroyAllWindows()
