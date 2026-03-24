#!/usr/bin/env python3
"""
Raspberry Pi Camera Module v2.1 live preview
"""

import sys
sys.path.insert(0, "/usr/lib/python3/dist-packages")

from picamera2 import Picamera2, Preview
import os
import time

os.environ["WAYLAND_DISPLAY"] = "wayland-0"
os.environ["XDG_RUNTIME_DIR"] = "/run/user/1000"
os.environ["QT_QPA_PLATFORM"] = "wayland"

def main():
    cam = Picamera2()

    # Configure preview with camera v2.1 native resolution (3280x2464, preview scaled down)
    config = cam.create_preview_configuration(
        main={"size": (1920, 1080)},
        display="main"
    )
    cam.configure(config)

    cam.start_preview(Preview.QT)
    cam.start()

    print("Camera preview started. Press Ctrl+C to stop.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping camera...")
    finally:
        cam.stop_preview()
        cam.stop()
        cam.close()

if __name__ == "__main__":
    main()
