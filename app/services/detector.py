import cv2

qr_detector = cv2.QRCodeDetector()


class QRDetector:
    @staticmethod
    def detect(frame):
        detections = []

        retval, decoded_info, points, _ = qr_detector.detectAndDecodeMulti(frame)

        if retval and points is not None:
            for data, pts in zip(decoded_info, points):
                if not data:
                    continue

                detections.append(
                    {
                        "data": data,
                        "points": pts.astype(int).tolist(),
                    }
                )

        return detections