#!/usr/bin/env python3
"""
Raspberry Pi Camera Module v2.1 拍照
用法: python3 take_photo.py [檔名]
預設存為 photo_YYYYMMDD_HHMMSS.jpg
"""

import os
import sys

# 加入系統套件路徑，讓 conda 環境也能找到 picamera2
sys.path.insert(0, "/usr/lib/python3/dist-packages")

import time
from datetime import datetime
from picamera2 import Picamera2

def main():
    # 決定檔名
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"photo_{timestamp}.jpg"

    cam = Picamera2()

    config = cam.create_still_configuration(
        main={"size": (3280, 2464)}  # Camera v2.1 最高解析度
    )
    cam.configure(config)
    cam.start()

    # 等相機自動曝光穩定
    time.sleep(2)

    cam.capture_file(filename)
    cam.stop()
    cam.close()

    print(f"已儲存：{os.path.abspath(filename)}")

if __name__ == "__main__":
    main()
