# 🖼️ Image Packing PDF Generator

## 📘 Overview

This project arranges a set of images of random sizes and shapes into a **PDF** efficiently, minimizing space while preserving aspect ratios.
It includes preprocessing (cropping & transparency removal), compression, and a packing algorithm based on **rectangle bin packing (Guillotine method)**.

---

## 🚀 Setup Instructions

### 1️⃣ Create & activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Generate sample images

```bash
python sample_data_generation.py
```

### 4️⃣ Run the PDF generator

```bash
python task_1_starter_code.py --input_dir input_images --output_pdf output.pdf
```

---

## ⚙️ Command-line Arguments

| Argument        | Description                              | Default        |
| --------------- | ---------------------------------------- | -------------- |
| `--input_dir`   | Folder containing input images           | `input_images` |
| `--output_pdf`  | Output PDF filename                      | `output.pdf`   |
| `--page_size`   | Page size for the PDF (`A4` or `LETTER`) | `A4`           |
| `--compression` | JPEG compression quality (1–100)         | `80`           |

---

## 🧠 Features

* Removes transparent backgrounds.
* Compresses images to reduce file size.
* Packs images efficiently using rectangle packing.
* Supports CLI with configurable parameters.
* Handles errors (missing files, invalid images).

---

## 🧾 Example Usage

```bash
python task_1_starter_code.py --input_dir input_images --output_pdf packed.pdf --compression 75
```

---

## 🧩 Output

A generated **output.pdf** file containing all images arranged efficiently on A4 or Letter pages.

---

## 👩‍💻 Dependencies

* **Pillow** — image processing
* **ReportLab** — PDF generation

Install via:

```bash
pip install -r requirements.txt
```

---

## 📂 Project Structure

```
├── input_images/              # Folder with generated PNGs
├── output.pdf                 # Generated PDF
├── task_1_starter_code.py     # Main script
├── sample_data_generation.py  # Script to generate test images
├── requirements.txt
└── README.md
```
