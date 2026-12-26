# AIRCTRL — Gesture-controlled devices

AIRCTRL uses the laptop camera for hand tracking. The website can control its own page, and a separate local companion can translate gestures into laptop mouse input.

## Current implementation

- Browser: MediaPipe hand tracking, page pointer/click/scroll.
- Desktop companion: authenticated local bridge for system-wide mouse movement, click and scroll.
- Android: native companion is not implemented yet.
- iPhone: unrestricted control of other apps is not available to ordinary iOS apps; future support must use approved Shortcuts/App Intents and accessibility features.

## Windows laptop setup

1. Install Python 3.11 or newer.
2. Download this repository.
3. Open PowerShell in the repository folder and run:
   ```powershell
   py -m pip install -r companion/requirements.txt
   py companion/desktop_bridge.py
   ```
4. Keep the terminal open. Copy the private pairing token it prints.
5. Open AIRCTRL at https://airctrl-git-main-karki-ai.vercel.app, paste the token into **Desktop bridge**, and connect.
6. Start the camera. Point to move the system pointer, pinch to click, and use two fingers to scroll.
7. Disconnect in the website or press Ctrl+C in the terminal to stop the bridge.

The bridge binds only to 127.0.0.1, checks the browser origin, requires a private token, and accepts only mouse movement/click/scroll. Do not share the token or expose port 8765 to the internet. PyAutoGUI's top-left-corner fail-safe is enabled.

## Notes

- This is an early prototype and has not been tested on the user's laptop/browser.
- Browser support for a deployed HTTPS page connecting to a localhost WebSocket may vary. If the browser blocks it, the bridge connection will show an error; do not disable browser security.
- The first bridge intentionally does not launch apps, type passwords, or execute arbitrary commands.
- Android requires a separate Kotlin app and explicit Accessibility permission; it is not included yet.
- iPhone cannot provide unrestricted system-wide control. Use only supported Shortcuts/App Intents and accessibility APIs.

## Next steps

1. Verify the Windows bridge and local WebSocket connection on the target laptop.
2. Implement Android companion with explicit permission screens and an allowlisted action set.
3. Add supported iPhone Shortcuts/App Intents workflows.
4. Add secure device pairing for cross-device actions.
