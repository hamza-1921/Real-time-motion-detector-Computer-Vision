# Real-Time Motion Detector with OpenCV

A lightweight, real-time computer vision security script written in Python using OpenCV. The program tracks movement through a webcam feed by calculating frame-by-frame absolute differences, applying image processing techniques (grayscale conversion, Gaussian blurring, and thresholding), and drawing bounding boxes around active movement.

## 🌟 Key Features
- **Real-Time Video Analytics:** Processes live webcam feeds frame-by-frame.
- **Noise Suppression:** Utilizes Gaussian Blur and binary thresholding to remove ambient camera noise.
- **Contour Detection:** Groups pixel differences into bounding boxes to track moving objects.
- **Dynamic Overlay:** Renders visual status indicators and bounding boxes directly onto the live feed.

## 🛠️ Requirements & Installation

Make sure you have Python 3 installed, then install OpenCV:

```bash
pip install opencv-python
