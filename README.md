# Running Distance OCR

A lightweight Computer Vision + OCR project that automatically extracts walking/running distance data from fitness screenshots and calculates total traveled distance.

## Features

* Batch process multiple screenshots
* Extract distance values automatically using OCR
* Calculate total traveled distance
* Image preprocessing with OpenCV
* Regex-based text parsing
* Linux-based workflow

## Tech Stack

* Python
* OpenCV
* Tesseract OCR
* Regex
* Linux

## Project Structure

```text
fitness-ocr/
│
├── images/
├── main.py
├── requirements.txt
└── README.md
```

## Installation

Clone repository:

```bash
git clone https://github.com/Truongle205/Running.git
cd Running
```

Create virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install opencv-python pytesseract pillow
```

Install Tesseract OCR (Ubuntu/Debian):

```bash
sudo apt update
sudo apt install tesseract-ocr
```

## Usage

Put screenshots into the `images/` folder.

Run:

```bash
python main.py
```

Example output:

```text
IMG_7863.PNG: Không tìm thấy
IMG_8003.PNG: 3.54 KM
IMG_8390.PNG: 1.01 KM
IMG_7427.PNG: 3.0 KM
IMG_8168.PNG: 1.41 KM
IMG_7429.PNG: 1.75 KM
IMG_7872.PNG: 1.68 KM
IMG_8163.PNG: 3.08 KM

==========
Tổng ảnh: 111
Đọc được: 104
TỔNG KM: 245.99 KM

```

## OCR Pipeline

```text
Input Screenshot
        ↓
Image Cropping
        ↓
Grayscale Conversion
        ↓
Threshold Processing
        ↓
OCR Extraction
        ↓
Regex Parsing
        ↓
Distance Aggregation
```

## Future Improvements

* CSV/Excel export
* Streamlit dashboard
* Automatic date extraction
* Accuracy benchmarking
* Support multiple UI themes
* Duplicate screenshot detection
* Real-time analytics

## Motivation

This project was created to explore practical applications of:

* Computer Vision
* OCR systems
* Image preprocessing
* Automation pipelines
* Data extraction from mobile UI screenshots

## License

MIT License
