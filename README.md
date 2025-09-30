# Real-Time Face Detection (OpenCV + MediaPipe)

A minimal, real-time face detection app that uses a webcam stream to detect faces and draw bounding boxes with confidence scores. Built with OpenCV for capture/rendering and MediaPipe Face Detection for efficient on-device inference.

---

## Problem Statement
Detect faces reliably and efficiently from a live camera feed for interactive use cases such as HCI prototypes, analytics dashboards, and camera UX overlays.

---

## Objectives
Real-time multi-face detection from the default webcam.
Draw bounding boxes and show a confidence score per face.
Keep the implementation lightweight, readable, and CPU-friendly.

---

## Methodology
Capture frames with OpenCV’s VideoCapture.
Convert BGR frames to RGB before inference (MediaPipe expects RGB).
Use MediaPipe Face Detection to obtain relative bounding boxes and confidence.
Convert relative coordinates to pixels and render overlays with OpenCV.

---

## Features
Real-time detection and rendering.
Multi-face support with per-face confidence labels.
Compact script that’s easy to extend/integrate.

---

## Requirements
Python 3.8+
opencv-python
mediapipe

---

## Results
Draws bounding boxes and confidence scores on detected faces in real time.
Smooth performance on typical laptop webcams under normal lighting.

---

## Limitations
Detection only; no identity recognition or tracking across frames.
Sensitive to lighting, occlusions, and motion blur.

---

## Troubleshooting
“Could not open webcam”: close other apps using the camera or change index (e.g., VideoCapture(1)).
No detections: improve lighting, face the camera, or lower min_detection_confidence (e.g., 0.3).
Mirrored view undesired: remove cv2.flip(frame, 1).

---

## Roadmap
Upgrade to MediaPipe Tasks “Face Detector” API.
Add Face Mesh for landmarks and AR overlays.
Integrate tracking for persistent IDs.
Add recognition via 
embeddings (FaceNet/ArcFace).

