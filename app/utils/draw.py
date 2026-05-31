import cv2


def draw_qr(frame, detections):
    for det in detections:
        pts = det["points"][0]

        for i in range(4):
            pt1 = tuple(pts[i])
            pt2 = tuple(pts[(i + 1) % 4])

            cv2.line(frame, pt1, pt2, (0, 255, 0), 3)

        cv2.putText(
            frame,
            det["data"],
            tuple(pts[0]),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2,
        )

    return frame