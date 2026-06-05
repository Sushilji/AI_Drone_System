import cv2
from ultralytics import YOLO


class VisionEngine:

    def __init__(self):

        self.model = YOLO("yolov8n.pt")

    def process_frame(self, frame):

        human_count = 0
        vehicle_count = 0
        animal_count = 0

        results = self.model(frame)

        for r in results:

            for box in r.boxes:

                cls = int(box.cls[0])

                x1, y1, x2, y2 = map(
                    int,
                    box.xyxy[0]
                )

                if cls == 0:

                    human_count += 1
                    label = "Person"

                elif cls in [2, 3, 5, 7]:

                    vehicle_count += 1
                    label = "Vehicle"

                elif cls in [16, 17, 18, 19, 20, 21, 22, 23]:

                    animal_count += 1
                    label = "Animal"

                else:

                    continue

                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    label,
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

        return (
            frame,
            human_count,
            vehicle_count,
            animal_count
        )