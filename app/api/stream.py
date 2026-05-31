from fastapi import APIRouter, Query
from fastapi.responses import StreamingResponse

from app.services.video import VideoStream

router = APIRouter()


@router.get("/stream")
def stream(
    source: str = Query(
        default="0",
        description="0=webcam, RTSP URL, HTTP MJPEG URL, IP camera URL",
    )
):
    video = VideoStream(source)

    return StreamingResponse(
        video.frames(),
        media_type="multipart/x-mixed-replace; boundary=frame",
    )