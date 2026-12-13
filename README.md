# 🌾 Grain Detection and Counting System

A Python-based computer vision project focused on detecting and counting individual rice grains using **OpenCV and NumPy**. The project explores image processing techniques to identify grain boundaries and analyse individual grains.

**Project Status:** 🚧 Work in Progress

## 🎯 Project Objective

To develop an image-processing system that can identify individual rice grains from an image, detect their boundaries, and eventually calculate their dimensions and count them automatically.

## 🛠️ Technologies Used

- **Python** – Core programming language
- **OpenCV** – Image processing and computer vision
- **NumPy** – Numerical operations and image array manipulation

## ⚙️ Implementation Pipeline

The project follows these image-processing stages:

1. **Image Reading and Inspection** – Load the rice image and inspect its dimensions and channels.
2. **Grayscale Conversion** – Convert the original image into grayscale.
3. **Gaussian Blurring** – Reduce image noise and smooth the image.
4. **Thresholding** – Convert the grayscale image into a binary image.
5. **Morphological Operations** – Experiment with erosion, dilation, opening, and closing.
6. **Contour Detection** – Identify the boundaries of rice grains.
7. **Area and Dimension Analysis** – Calculate individual grain measurements.
8. **Grain Counting** – Detect and count individual grains using image-processing techniques.

## 📂 Project Structure

```text
Grain-Detection-and-Counting-System/
│
├── grainsorter.py
├── rice.png
├── README.md
│
└── output/
    └── processed_images/
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/grain-sorter-and-image-processing-system.git
```

### 2. Navigate to the project directory

```bash
cd grain-sorter-and-image-processing-system
```

### 3. Install dependencies

```bash
pip install opencv-python numpy
```

### 4. Run the project

```bash
python grainsorter.py
```

## 📌 Current Progress

- [x] Image reading and inspection
- [x] Grayscale conversion
- [x] Gaussian blurring
- [x] Binary thresholding
- [x] Morphological operations
- [ ] Contour detection
- [ ] Grain area and dimension calculation
- [ ] Individual grain counting

## 🔮 Future Improvements

- Improve detection of overlapping and touching grains.
- Calculate individual grain dimensions and area.
- Implement accurate automated grain counting.
- Explore advanced image segmentation techniques.

## 👨‍💻 Author

**Navnit Mishra**

Electronics and Computer Engineering Student

[GitHub Profile](https://github.com/nnnavitmishra1-png)

---

*This project is being developed as a hands-on learning initiative in Python programming, computer vision, and image processing.*
