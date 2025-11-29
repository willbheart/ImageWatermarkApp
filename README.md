# Watermark Desktop Application

A Python desktop application for adding watermarks to images using Tkinter and Pillow.

## Features

- Add text watermarks with custom font, size, and color
- Add image watermarks with opacity control
- Multiple watermark positions (top-left, top-right, bottom-left, bottom-right, center)
- Real-time preview
- Support for common image formats (JPG, PNG, BMP, GIF)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/ImageWatermarkApp.git
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Run the application:
```bash
python main.py
```

## Usage

1. Select an image to watermark
2. Choose between text or image watermark
3. Configure watermark settings
4. Preview the result
5. Save the watermarked image

## Project Structure

```text
ImageWatermarkApp/
├── main.py                 # Main application entry point
├── gui.py                  # GUI implementation
├── image_processor.py      # Image processing logic
├── watermark_strategies.py # Watermark strategies
├── requirements.txt        # Dependencies
└── README.md               # This file
```

## Technologies Used

- Python 3.x
- Tkinter (GUI)
- Pillow (Image processing)