from PIL import Image

# 3×3 Gaussian kernel (σ ≈ 1)
GAUSSIAN_KERNEL = [
    [1, 2, 1],
    [2, 4, 2],
    [1, 2, 1]
]
KERNEL_SUM = 16  # normalization factor


def gaussian_blur(image):
    width, height = image.size
    pixels = image.load()

    # output image
    output = Image.new("RGB", (width, height))
    out_pixels = output.load()

    # apply Gaussian blur convolution
    for x in range(1, width - 1):
        for y in range(1, height - 1):
            r = g = b = 0

            for i in range(-1, 2):
                for j in range(-1, 2):
                    weight = GAUSSIAN_KERNEL[i + 1][j + 1]
                    pr, pg, pb = pixels[x + i, y + j]

                    r += pr * weight
                    g += pg * weight
                    b += pb * weight

            out_pixels[x, y] = (r // KERNEL_SUM, g // KERNEL_SUM, b // KERNEL_SUM)

    return output


def unsharp_mask(original, blurred):
    width, height = original.size
    ori_px = original.load()
    blur_px = blurred.load()

    mask = Image.new("RGB", (width, height))
    mask_px = mask.load()

    for x in range(width):
        for y in range(height):
            r1, g1, b1 = ori_px[x, y]
            r2, g2, b2 = blur_px[x, y]

            # edge details = original - blurred
            mask_px[x, y] = (r1 - r2, g1 - g2, b1 - b2)

    return mask


def alpha_blend(original, mask, alpha):
    width, height = original.size
    ori_px = original.load()
    mask_px = mask.load()

    output = Image.new("RGB", (width, height))
    out_px = output.load()

    for x in range(width):
        for y in range(height):
            r1, g1, b1 = ori_px[x, y]
            r2, g2, b2 = mask_px[x, y]

            # sharpen = original + alpha * mask
            r = int(r1 + alpha * r2)
            g = int(g1 + alpha * g2)
            b = int(b1 + alpha * b2)

            # clamp to valid range
            r = max(0, min(255, r))
            g = max(0, min(255, g))
            b = max(0, min(255, b))

            out_px[x, y] = (r, g, b)

    return output


def main():
    img_path = input("Enter image path: ")
    alpha = float(input("Enter sharpening strength α (0.5 - 2.0 recommended): "))

    img = Image.open(img_path).convert("RGB")

    print("Applying Gaussian blur...")
    blurred = gaussian_blur(img)

    print("Extracting detail mask...")
    mask = unsharp_mask(img, blurred)

    print("Applying alpha blending...")
    enhanced = alpha_blend(img, mask, alpha)

    enhanced.save("enhanced_output.jpg")
    print("Enhanced image saved as enhanced_output.jpg ✅")


if __name__ == "__main__":
    main()
