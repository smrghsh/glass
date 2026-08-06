"""Serve the sketch and receive rendered frames from the browser.

Run `python3 render_server.py [port]` (default 8471), open the sketch, and
hit the "record" button (or visit ?render&secs=12&fps=30). Frames land in
renders/frames/, and when the render finishes they are encoded with ffmpeg
into renders/glass-1080x1920-<timestamp>.mp4.
"""
import base64
import http.server
import json
import os
import shutil
import subprocess
import sys
import time

PROJECT = os.path.dirname(os.path.abspath(__file__))
RENDERS = os.path.join(PROJECT, "renders")
FRAMES = os.path.join(RENDERS, "frames")
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8471


def encode(fps):
    ffmpeg = shutil.which("ffmpeg") or "/opt/homebrew/bin/ffmpeg"
    if not os.path.exists(ffmpeg):
        print("ffmpeg not found — frames left in", FRAMES)
        return
    out = os.path.join(
        RENDERS, f"glass-1080x1920-{time.strftime('%Y%m%d-%H%M%S')}.mp4"
    )
    subprocess.run(
        [
            ffmpeg, "-y", "-framerate", str(fps),
            "-i", os.path.join(FRAMES, "f%04d.png"),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
            "-movflags", "+faststart", out,
        ],
        check=True,
        capture_output=True,
    )
    print("encoded", out)


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=PROJECT, **kwargs)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)
        if self.path.startswith("/frame/"):
            n = int(self.path.rsplit("/", 1)[-1])
            if n == 0:
                shutil.rmtree(FRAMES, ignore_errors=True)
                os.makedirs(FRAMES, exist_ok=True)
            b64 = body.decode().split(",", 1)[1]
            with open(os.path.join(FRAMES, f"f{n:04d}.png"), "wb") as f:
                f.write(base64.b64decode(b64))
        elif self.path == "/done":
            try:
                fps = json.loads(body).get("fps", 30)
            except (ValueError, AttributeError):
                fps = 30
            with open(os.path.join(FRAMES, "RENDER_DONE"), "w") as f:
                f.write("done")
            encode(fps)
        self.send_response(200)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    os.makedirs(FRAMES, exist_ok=True)
    print(f"serving {PROJECT} on http://localhost:{PORT}")
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
