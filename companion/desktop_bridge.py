#!/usr/bin/env python3
"""AIRCTRL local desktop bridge. Mouse-only, loopback-only, token authenticated."""
import asyncio, json, secrets, pathlib, sys
import pyautogui
from websockets.asyncio.server import serve

HOST = "127.0.0.1"
PORT = 8765
TOKEN_FILE = pathlib.Path(__file__).with_name("airctrl.token")
ALLOWED_ORIGINS = {
    "https://airctrl-git-main-karki-ai.vercel.app",
    "https://airctrl-p5tra3jp9-karki-ai.vercel.app",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
}
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0

def load_token():
    if TOKEN_FILE.exists():
        token = TOKEN_FILE.read_text(encoding="utf-8").strip()
        if token:
            return token
    token = secrets.token_urlsafe(24)
    TOKEN_FILE.write_text(token, encoding="utf-8")
    try:
        TOKEN_FILE.chmod(0o600)
    except OSError:
        pass
    return token

async def handler(ws):
    authenticated = False
    try:
        async for raw in ws:
            if len(raw) > 2048:
                await ws.close(code=1009, reason="Message too large")
                return
            try:
                msg = json.loads(raw)
            except Exception:
                continue
            if not authenticated:
                if msg.get("type") == "auth" and secrets.compare_digest(str(msg.get("token", "")), TOKEN):
                    authenticated = True
                    await ws.send(json.dumps({"type": "ready", "screen": list(pyautogui.size())}))
                else:
                    await ws.close(code=1008, reason="Pairing token rejected")
                    return
                continue
            action = msg.get("action")
            if action == "move":
                x = max(0.0, min(1.0, float(msg.get("x", 0))))
                y = max(0.0, min(1.0, float(msg.get("y", 0))))
                width, height = pyautogui.size()
                pyautogui.moveTo(round(x * (width - 1)), round(y * (height - 1)), duration=0)
            elif action == "click":
                pyautogui.click()
            elif action == "scroll":
                amount = max(-5, min(5, int(msg.get("amount", 0))))
                if amount:
                    pyautogui.scroll(amount)
            elif action == "ping":
                await ws.send(json.dumps({"type": "pong"}))
    except (asyncio.CancelledError, Exception):
        pass

async def main():
    print("\nAIRCTRL DESKTOP BRIDGE")
    print("Only local mouse movement, click and scroll are enabled.")
    print("Pairing token (enter this in AIRCTRL; keep it private):")
    print(TOKEN)
    print("\nListening on 127.0.0.1:8765. Press Ctrl+C to stop.")
    async with serve(handler, HOST, PORT, origins=ALLOWED_ORIGINS, max_size=2048, ping_interval=20):
        await asyncio.Future()

TOKEN = load_token()
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nAIRCTRL bridge stopped.")
