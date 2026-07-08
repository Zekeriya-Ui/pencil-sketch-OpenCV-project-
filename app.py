import cv2
import numpy as np
from pathlib import Path

INPUT = Path('assets/1000096806.jpg')
OUT_DIR = Path('output')
OUT_DIR.mkdir(exist_ok=True)

img = cv2.imread(str(INPUT))
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
inv = 255 - gray
blur = cv2.GaussianBlur(inv, (21, 21), 0)
sketch = cv2.divide(gray, 255 - blur, scale=256)
gauss = cv2.GaussianBlur(sketch, (0, 0), 3)
sharpen = cv2.addWeighted(sketch, 1.5, gauss, -0.5, 0)

cv2.imwrite(str(OUT_DIR / 'grayscale.jpg'), gray)
cv2.imwrite(str(OUT_DIR / 'inverted.jpg'), inv)
cv2.imwrite(str(OUT_DIR / 'blur.jpg'), blur)
cv2.imwrite(str(OUT_DIR / 'pencil_sketch.jpg'), sketch)
cv2.imwrite(str(OUT_DIR / 'pencil_sketch_sharpen.jpg'), sharpen)
print('Generated sketch outputs in output/')
