# Medium Level Project

## Steps to Run the Program (Usage Instructions)

1. Place the input images in this folder (`a1` & `a2`, `b1` & `b2`).
2. Run the program:
   ```bash
   python blend.py
   ```
3. Enter the image paths and blend ratio when prompted (for example, `a1.jpg, a2.jpg, 0.3`).
4. The program displays and saves the blended image.

## Documentation

### Aim

To blend two images by resizing one image using bilinear interpolation and then performing pixel-wise alpha blending to obtain a smooth combined result.

### Theory

#### Image Blending

Image blending combines two images using a weight factor α (alpha).

#### Alpha Blending Formula

```text
Output = (1 - α)A + αB
```

- `α = 0` → Only image A visible
- `α = 1` → Only image B visible
- `0 < α < 1` → Smooth mix

### Algorithm

1. Input two image file paths.
2. Load both images and convert to RGB.
3. Resize second image to match size of first using manual bilinear interpolation.
4. For each pixel:
   - Extract R, G, B values from both images.
   - Apply alpha blending formula.
5. Save the final blended image.
6. Display the blended result.

### Conclusion

In this project, we successfully blended two images by first resizing one image using bilinear interpolation and then applying alpha blending.
