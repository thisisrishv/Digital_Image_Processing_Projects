# Easy Level Project

## Steps to Run the Program (Usage Instructions)

1. Place the input images in this folder (`a`, `b`).
2. Run the program:
   ```bash
   python resize.py
   ```
3. Enter the image path when prompted (for example, `a.jpeg` or `b.jpg`).
4. Enter the desired height and width (for example, `2000, 2000`).
5. The program resizes the image using nearest neighbour and bilinear interpolation and saves the results.

## Documentation

### Aim

To resize an image using Nearest Neighbour and Bilinear Interpolation techniques and compare their performance and visual quality in digital image processing.

### Theory

Image resizing is a fundamental process in Digital Image Processing used to change the dimensions of an image. When an image is scaled, new pixel values must be estimated.

#### Nearest Neighbour Interpolation

- Simplest technique
- Chooses the value of the closest pixel
- Fast computation
- Produces pixelated/blocky appearance when scaling up
- Best for icons, pixel art, low-resource systems

Mapping formula:

```text
oldX = floor(x * W_original / W_new)
oldY = floor(y * H_original / H_new)
```

#### Bilinear Interpolation

- Uses four nearest pixels to compute new pixel value
- Weighted average based on distance
- Produces smooth and natural results
- Slightly slower than nearest-neighbour

Formula:

```text
I(x, y) = I00(1 - dx)(1 - dy) + I10(dx)(1 - dy)
        + I01(1 - dx)(dy) + I11(dx)(dy)
```

where:

- `(dx, dy)` = fractional pixel distance
- `Iij` = intensities of surrounding pixels

### Result

- Image successfully resized using both methods.
- Nearest Neighbour → Fast but pixelated output
- Bilinear → Higher quality, smooth output
- Experimental results match theoretical expectations.

### Conclusion

Nearest Neighbour interpolation provides high speed but lower visual quality, making it suitable for simple graphics and real-time systems. Bilinear interpolation offers smoother results with better visual quality and is suitable for photographic and high-quality applications. This experiment demonstrates the trade-off between speed and image quality in interpolation techniques.
