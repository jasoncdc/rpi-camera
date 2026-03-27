#!/usr/bin/env python3
"""
即時預覽 + 按鈕拍高畫質照片（供 YOLO 訓練用）
按下 GPIO17 拍照，存到 HQ_camera/images/
"""

import sys
sys.path.insert(0, "/usr/lib/python3/dist-packages")

import os
import time
from datetime import datetime
from picamera2 import Picamera2, Preview
from gpiozero import Button

os.environ["WAYLAND_DISPLAY"] = "wayland-0"
os.environ["XDG_RUNTIME_DIR"] = "/run/user/1000"
os.environ["QT_QPA_PLATFORM"] = "wayland"

BUTTON_PIN = 17
SAVE_DIR = "/home/oasis2/jasonOffice/cdc/rpi-camera/HQ_camera/images/egg"

photo_count = 0

def capture(cam):
    global photo_count
    os.makedirs(SAVE_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(SAVE_DIR, f"img_{timestamp}.jpg")

    # 切換到高畫質靜態設定拍照
    cam.switch_mode_and_capture_file(
        cam.create_still_configuration(main={"size": (3280, 2464)}),
        filename
    )

    photo_count += 1
    print(f"[{photo_count}] 已儲存：{filename}")

def main():
    button = Button(BUTTON_PIN, pull_up=True, bounce_time=0.05)

    cam = Picamera2()

    # 預覽用較低解析度，流暢顯示
    preview_config = cam.create_preview_configuration(
        main={"size": (1280, 720)},
        display="main"
    )
    cam.configure(preview_config)
    cam.start_preview(Preview.QT)
    cam.start()
    time.sleep(2)

    print("即時預覽已啟動")
    print(f"按下按鈕拍照（3280x2464），照片存到：{SAVE_DIR}")
    print("Ctrl+C 離開")

    button.when_pressed = lambda: capture(cam)

    try:
        while True:
            time.sleep(0.1)
    except KeyboardInterrupt:
        print(f"\n共拍了 {photo_count} 張，結束")
    finally:
        cam.stop_preview()
        cam.stop()
        cam.close()

if __name__ == "__main__":
    main()
