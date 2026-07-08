# Pencil Sketch with OpenCV

This project converts a color image into a pencil-sketch style image using OpenCV.

## Steps
1. Convert RGB image to grayscale.
2. Invert the grayscale image.
3. Blur the inverted image.
4. Dodge blend the grayscale image against the blurred inverse.
5. Optionally sharpen the result.

## Run
```bash
pip install opencv-python numpy
python app.py
```

## Files
- `assets/1000096806.jpg` - input image
- `app.py` - processing script
- `output/` - generated sketch images
