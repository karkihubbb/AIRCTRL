# AIRCTRL — Browser Gesture Prototype

A browser-based hand-tracking experiment using the webcam and MediaPipe Tasks Vision.

## Run locally
1. Open a terminal in this folder.
2. Run `py -m http.server 8000` (or `python -m http.server 8000`).
3. Visit http://localhost:8000.
4. Select **Enable camera** and allow webcam access.

The app needs an HTTPS origin or localhost and an internet connection to load MediaPipe and its hand-landmark model.

## Gestures
- Index finger: move the page pointer.
- Thumb + index pinch: click an element under the pointer.
- Two fingers: scroll the page.
- Closed fist: pause gesture actions.

## Important limitation
This is a website prototype. It interacts with elements and scrolling inside this page; it does not control the Windows/macOS desktop or other applications. A separate native companion controller would be required for system-wide input.

Camera processing runs in the browser tab. This prototype has not been verified on every device/browser; GPU delegate support may vary.
