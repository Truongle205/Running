import cv2
import pytesseract
import re
import os

IMAGE_DIR = "images"

total_km = 0
results = []

total_images = 0

for filename in os.listdir(IMAGE_DIR):

    if not filename.lower().endswith((".png", ".jpg", ".jpeg")):
        continue

    total_images += 1

    path = os.path.join(IMAGE_DIR, filename)

    img = cv2.imread(path)

    if img is None:
        print(f"Không đọc được {filename}")
        continue

    # crop
    crop = img[1050:1500, 200:750]

    gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)

    _, thresh = cv2.threshold(
        gray,
        150,
        255,
        cv2.THRESH_BINARY
    )

    text = pytesseract.image_to_string(
        thresh,
        config='--psm 6'
    )

    match = re.search(
        r'(\d+(\.\d+)?)\s*KM',
        text,
        re.IGNORECASE
    )

    if match:

        km = float(match.group(1))

        total_km += km

        results.append((filename, km))

        print(f"{filename}: {km} KM")

    else:
        print(f"{filename}: Không tìm thấy")

print("\n==========")

print(f"Tổng ảnh: {total_images}")

print(f"Đọc được: {len(results)}")

print(f"TỔNG KM: {total_km:.2f} KM")
