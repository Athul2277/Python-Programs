from ultralytics import YOLO

model = YOLO("yolov8n.pt")
image = "warehouse.jpg"
results = model(image)
for result in results:
    for class_id, count in result.names.items():
        detected = (result.boxes.cls == class_id).sum().item()
        if detected:
            print(class_id, ":", count, "=", detected)
