# Hard Level Project

## Steps to Run the Program (Usage Instructions)

1. Place the input images in this folder (`a`, `b`).
2. Run the program:
   ```bash
   python enhance.py
   ```
3. Enter the image path and sharpening strength when prompted (for example, `a, 1.8`).
4. The program saves the enhanced image.

## Documentation

### Aim

To enhance an image by improving sharpness and clarity using Gaussian blur, unsharp masking, and alpha blending techniques in Python (Pillow library).

### Objective

- To understand high-pass and low-pass filtering in image processing
- To create an unsharp mask for sharpening critical edges
- To blend original and sharpened images for natural-looking enhancement

### Theory

#### Gaussian Blur

Gaussian blur is a smoothing technique where each pixel value is replaced by a weighted average of its neighbouring pixels. The weights follow a Gaussian bell-curve distribution, giving higher importance to closer pixels.

- Removes noise
- Extracts low-frequency (smooth) information

Formula for Gaussian weight:

```text
G(x, y) = 1 / (2πσ²) * e^(-(x² + y²) / (2σ²))
```

Instead of manually evaluating the Gaussian equation for each pixel, we use a Gaussian kernel (mask) whose values already represent the Gaussian distribution.

#### Unsharp Masking

Unsharp masking enhances details by subtracting blur from original:

```text
Mask = Original - Blurred
Sharpened Image = Original + k * Mask
```

Where:

- Mask = edges + fine detail information
- `k` (strength) controls sharpening amount

Purpose: highlight high-frequency components (edges & details).

#### Alpha Blending

Alpha blending smoothly mixes original and sharpened image:

```text
Enhanced Image = α * Original + (1 - α) * Sharpened
```

- α near 0.5–0.9 gives best natural results
- Reduces over-sharpening artifacts

Alpha blending is used at the end to smoothly mix the sharpened image with the original so the enhancement looks natural and not over-sharpened or artificial.

### Algorithm

- Load input image
- Convert to RGB
- Create Gaussian blur manually using kernel convolution
- Subtract blurred image from original to get high-frequency mask
- Multiply mask by sharpening factor k
- Add amplified mask to original
- Blend sharpened image with original using α
- Save and show enhanced image

### Explanation

- Gaussian Blur: loops through 3x3 or 5x5 neighbourhood, applies Gaussian weights
- Unsharp Mask: subtracts blurred pixel from original to isolate detail
- Alpha Blending: combines original + sharpened for natural look

### Advantages

- Natural sharpening (no artificial look)
- Enhances edges and fine texture
- Works on medical, satellite and portrait images
- Fully implemented algorithm — not a library shortcut

### Application

- Mobile camera image enhancement
- Medical imaging (MRI, CT scan sharpening)
- Satellite image processing
- Forensics and surveillance video clarity
- Photoshop & Lightroom sharpening filters

### Conclusion

This project successfully demonstrates image enhancement using core DIP concepts. By applying Gaussian blur, extracting detail using unsharp masking, and blending results smoothly, we achieved a sharper and visually improved image. This technique is used widely in professional imaging systems and consumer camera pipelines.

### Extra Info

#### The End Goal of this Project

The end goal of your project is:

To enhance an image by sharpening important details and improving clarity while keeping the image natural and free from noise.

In simple terms: We are trying to make an image look sharper, clearer and better — like how phone cameras enhance photos automatically.

We are performing Image Enhancement using classical Digital Image Processing techniques.

We want to:

- Highlight fine details (edges, textures)
- Improve clarity without over-sharpening
- Remove low-frequency blur while keeping natural look
- Demonstrate real DIP algorithm (not just library function)

So the project is basically:

**Smart sharpening using Gaussian blur + unsharp mask + alpha blending**

This mimics real industry workflows (cameras, Photoshop, medical imaging).

#### How Are You Doing It? (Conceptual Flow)

Your method uses 3 main steps:

| Step | What You Do | Why |
| --- | --- | --- |
| 1️⃣ Gaussian Blur | Create a smooth, blurred version of original | To capture low-frequency information (background, smooth areas) |
| 2️⃣ Unsharp Mask | Subtract blurred image from original | To extract high-frequency details (edges, fine details) |
| 3️⃣ Alpha Blending | Blend sharpened image with original | To enhance without making it look artificial |
