# Sentry Eye

A local webcam demo built with Flask and OpenCV. A Haar cascade detects faces, and the bundled ONNX model assigns a facial expression label to each detected crop. The browser displays a stream of annotated JPEG frames.

For a comparison of detector input sizes on a prerecorded clip, see the [YuNet benchmark](https://github.com/Shoaib-Siddiq/face-detection-yunet).

## Run locally

Use Python 3.12 and a webcam. The bundled detector uses OpenCV 4. Run the following commands from the repository root.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests
python app.py
```

The startup test substitutes a camera and server. Running the app opens the default camera. Visit `http://127.0.0.1:5001` on the same computer, then press **Ctrl+C** in the terminal to stop the server and release the camera.

## Reading the overlay

The [detector](detect_faces.py) converts each face crop to a 64 × 64 grayscale image. When several faces are present, the status panel shows the last processed face. The fallback label is “Neutral” even when no face is detected. An expression label cannot establish what someone feels.

The [Flask app](app.py) listens on the loopback address with debugging disabled. The video feed has no authentication. Keep it local.
