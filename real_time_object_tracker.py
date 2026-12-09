
import cv2

model = cv2.dnn.readNetFromONNX("object_detection.onnx")
camera = cv2.VideoCapture(0)
while camera.isOpened():
    success, frame = camera.read()
    if not success:
        break
    height, width = frame.shape[:2]
    blob = cv2.dnn.blobFromImage(frame, 1 / 255.0, (640, 640), swapRB=True)
    model.setInput(blob)
    detections = model.forward()
    print("Detection output shape:", detections.shape)
    cv2.imshow("Object Tracking Input", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
camera.release()
cv2.destroyAllWindows()
