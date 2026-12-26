# AIRCTRL — Cross-platform gesture control

AIRCTRL is designed around one shared hand-gesture engine and small device-specific companions. The laptop camera is the intended camera source for this setup.

## Platform support: honest status

| Platform | Intended support | Current status |
|---|---|---|
| Windows 10 / 11 | Desktop pointer, click, scroll; later app/keyboard actions | Python desktop bridge prototype included; not yet tested on your machine |
| macOS | Desktop pointer, click, scroll; later app/keyboard actions | Same Python bridge; macOS Accessibility permissions are required; not yet tested |
| Linux | Desktop pointer, click, scroll; later app/keyboard actions | Same Python bridge; best supported on X11. Wayland support varies by desktop environment and security policy |
| Android | Supported navigation and UI actions with explicit Accessibility permission | Native app not built yet |
| iPhone / iOS | Supported Shortcuts/App Intents and accessibility workflows | Native integration not built; iOS does not permit unrestricted third-party control of arbitrary apps |

**Important:** “Cross-platform” means one product and gesture vocabulary with platform-specific integrations. It does not mean every OS allows identical control. In particular, an iPhone cannot be freely controlled like a Windows desktop by an ordinary third-party app.

## Current implementation

- Browser: MediaPipe hand tracking and in-page pointer/click/scroll.
- Desktop companion: authenticated, loopback-only bridge for system mouse movement, click and scroll.
- Android and iOS: roadmap only; no native companion is included yet.

## Desktop installation

Requires Python 3.11+.

### Windows 10 / 11 (PowerShell)

```powershell
py -m pip install -r companion/requirements.txt
py companion/desktop_bridge.py
```

### macOS (Terminal)

Install Python 3.11+ (for example from python.org), then:

```bash
python3 -m pip install -r companion/requirements.txt
python3 companion/desktop_bridge.py
```

When macOS asks, grant the terminal/Python process the required Accessibility permission in System Settings → Privacy & Security → Accessibility. Camera permission is requested by the browser.

### Linux (Terminal)

Install Python 3.11+, plus the system packages needed by PyAutoGUI for your distribution. On Debian/Ubuntu with an X11 desktop, a common setup is:

```bash
sudo apt install python3-tk python3-dev scrot
python3 -m pip install -r companion/requirements.txt
python3 companion/desktop_bridge.py
```

X11 is the intended Linux target for this prototype. On Wayland, global pointer control may be blocked or restricted; do not weaken desktop security to make it work.

## Pair the desktop bridge

1. Start the bridge using the command for your operating system.
2. Keep the terminal open. It prints a private pairing token.
3. Open https://airctrl-git-main-karki-ai.vercel.app.
4. Paste the token into **Desktop bridge** and connect.
5. Enable the laptop camera. Point moves the desktop pointer, pinch clicks, and two fingers scroll.
6. Disconnect in AIRCTRL or stop the bridge with Ctrl+C.

The bridge binds only to 127.0.0.1, checks the browser origin, requires the private token, and accepts only mouse movement/click/scroll. Never share the token or expose port 8765 to the internet. PyAutoGUI's top-left-corner fail-safe is enabled.

## Known limitations

- The companion is an early prototype; Windows, macOS and Linux builds still need testing on their target environments.
- Linux Wayland support varies and may not allow global pointer automation.
- Browser support for a deployed HTTPS page connecting to a localhost WebSocket can vary. If blocked, do not disable browser security.
- The first bridge does not launch apps, type passwords, or execute arbitrary commands.
- Android needs a separate Kotlin companion and explicit Accessibility permission.
- iPhone support must use the iOS capabilities Apple permits, such as Shortcuts/App Intents and accessibility features. Full arbitrary-app control is not available.

## Roadmap

1. Test and harden desktop support on Windows, macOS and Linux.
2. Build the Android companion with clear permission screens and an allowlisted action set.
3. Add iOS Shortcuts/App Intents workflows for supported actions.
4. Add secure pairing so one laptop camera can send permitted gestures to paired devices.
