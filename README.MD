# Drone QR Detection Server

Real-time QR code detection service built with FastAPI and OpenCV for drones, IP cameras, RTSP streams, and webcams.

The server receives a live video stream, detects QR codes in real time, overlays detection results on frames, and serves the processed stream through a web interface.

---

## Features

* Real-time QR code detection
* Multi-QR support
* RTSP stream support
* IP camera support
* USB webcam support
* Drone video feed support
* FastAPI backend
* MJPEG live streaming
* Dynamic camera source selection
* Lightweight and easy to deploy

---

## Supported Sources

### Local Webcam

```bash
http://localhost:8000/stream?source=0
```

### Multiple Webcams

```bash
http://localhost:8000/stream?source=1
```

```bash
http://localhost:8000/stream?source=2
```

### RTSP Cameras

```bash
http://localhost:8000/stream?source=rtsp://username:password@camera-ip:554/stream
```

### IP Cameras

```bash
http://localhost:8000/stream?source=http://camera-ip:8080/video
```

### DJI / Custom Drones

```bash
http://localhost:8000/stream?source=rtsp://drone-ip/live
```

### DJI Tello

```bash
http://localhost:8000/stream?source=udp://0.0.0.0:11111
```

---

## Project Structure

```text
qr-drone-detector/
│
├── app/
│   ├── api/
│   │   └── stream.py
│   │
│   ├── services/
│   │   ├── detector.py
│   │   └── video.py
│   │
│   ├── schemas/
│   ├── utils/
│   │   └── draw.py
│   │
│   └── main.py
│
├── web/
│   └── index.html
│
├── tests/
│
├── requirements.txt
├── run.py
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/drone-qr-detector.git

cd drone-qr-detector
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

Linux / macOS

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Server

Development mode:

```bash
python run.py
```

or

```bash
uvicorn app.main:app --reload
```

Server will be available at:

```text
http://localhost:8000
```

---

## API Endpoints

### Home

```http
GET /
```

Returns the web dashboard.

---

### Video Stream

```http
GET /stream
```

Query Parameters:

| Parameter | Type   | Description                                              |
| --------- | ------ | -------------------------------------------------------- |
| source    | string | Webcam index, RTSP URL, HTTP stream URL, or drone stream |

Example:

```http
GET /stream?source=0
```

```http
GET /stream?source=rtsp://192.168.1.10:8554/live
```

---

## Detection Output

Each detected QR code contains:

```json
{
  "data": "QR_PAYLOAD",
  "points": [
    [100, 200],
    [300, 200],
    [300, 400],
    [100, 400]
  ]
}
```

---

## Performance Notes

Recommended for:

* Drone navigation markers
* Warehouse inventory scanning
* Autonomous robotics
* UAV inspection systems
* Indoor localization
* Smart logistics

For long-range drone detection:

1. Detect marker regions with YOLO.
2. Crop regions of interest.
3. Decode QR codes using OpenCV.
4. Stream results through FastAPI.

This significantly improves detection accuracy at altitude.

---

## Future Improvements

* WebSocket detection events
* YOLOv8 QR proposal network
* Redis event streaming
* GPU acceleration
* Multi-camera management
* Object tracking (ByteTrack / DeepSORT)
* Docker deployment
* Kubernetes support
* MQTT integration
* Drone telemetry overlay

---

## Tech Stack

* FastAPI
* OpenCV
* NumPy
* Uvicorn
* Python 3.11+

---

## License

MIT License

Feel free to use, modify, and deploy in personal or commercial projects.
