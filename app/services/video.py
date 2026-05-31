import cv2

from app.services.detector import QRDetector
from app.utils.draw import draw_qr


class VideoStream:
    def __init__(self, source=0):
        self.source = source
        self.cap = None

    def connect(self):
        if self.cap:
            self.cap.release()

        # webcam indexes
        if str(self.source).isdigit():
            self.cap = cv2.VideoCapture(int(self.source))
        else:
            self.cap = cv2.VideoCapture(self.source)

    def frames(self):
        self.connect()

        while True:
            success, frame = self.cap.read()

            if not success:
                continue

            detections = QRDetector.detect(frame)

            frame = draw_qr(frame, detections)

            _, buffer = cv2.imencode(".jpg", frame)

            yield (
                b"--frame\r\n"
                b"Content-Type: image/jpeg\r\n\r\n"
                + buffer.tobytes()
                + b"\r\n"
            )