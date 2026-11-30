from PIL import Image

# ---------------------------------------------------
# Bilinear Interpolation Resize (Manual Implementation)
# ---------------------------------------------------
def resize_bilinear(img, new_width, new_height):
    original_width, original_height = img.size
    original_pixels = img.load()

    new_img = Image.new("RGB", (new_width, new_height))
    new_pixels = new_img.load()

    for x in range(new_width):
        for y in range(new_height):
            # Map output pixel to input coordinate
            old_x = x * (original_width / new_width)
            old_y = y * (original_height / new_height)

            x1 = int(old_x)
            y1 = int(old_y)
            x2 = min(x1 + 1, original_width - 1)
            y2 = min(y1 + 1, original_height - 1)

            dx = old_x - x1
            dy = old_y - y1

            # Four neighbors
            p1 = original_pixels[x1, y1]
            p2 = original_pixels[x2, y1]
            p3 = original_pixels[x1, y2]
            p4 = original_pixels[x2, y2]

            # Bilinear interpolation channel-wise
            r = (p1[0]*(1-dx)*(1-dy) + p2[0]*dx*(1-dy) + p3[0]*(1-dx)*dy + p4[0]*dx*dy)
            g = (p1[1]*(1-dx)*(1-dy) + p2[1]*dx*(1-dy) + p3[1]*(1-dx)*dy + p4[1]*dx*dy)
            b = (p1[2]*(1-dx)*(1-dy) + p2[2]*dx*(1-dy) + p3[2]*(1-dx)*dy + p4[2]*dx*dy)

            new_pixels[x, y] = (int(r), int(g), int(b))

    return new_img


# ---------------------------------------------------
# Alpha Blending
# ---------------------------------------------------
def blend_images(img1_path, img2_path, alpha=0.5):
    img1 = Image.open(img1_path).convert("RGB")
    img2 = Image.open(img2_path).convert("RGB")

    # Resize second image to match first (manual bilinear)
    img2_resized = resize_bilinear(img2, img1.width, img1.height)

    blended = Image.new("RGB", (img1.width, img1.height))
    pix1 = img1.load()
    pix2 = img2_resized.load()
    pix_blend = blended.load()

    for x in range(img1.width):
        for y in range(img1.height):
            r = int((1 - alpha) * pix1[x, y][0] + alpha * pix2[x, y][0])
            g = int((1 - alpha) * pix1[x, y][1] + alpha * pix2[x, y][1])
            b = int((1 - alpha) * pix1[x, y][2] + alpha * pix2[x, y][2])

            pix_blend[x, y] = (r, g, b)

    blended.save("blended_output.jpg")
    blended.show()
    print("\n✅ Image blending completed successfully!")
    print("✅ Output saved as: blended_output.jpg\n")


# ---------------------------------------------------
# Main Function (User Input)
# ---------------------------------------------------
def main():
    print("=== Image Blending using Bilinear Resizing ===")

    img1_path = input("Enter first image path: ")
    img2_path = input("Enter second image path: ")
    alpha = float(input("Enter blending alpha (0 to 1, e.g., 0.6): "))

    blend_images(img1_path, img2_path, alpha)

    print("🎉 Program executed successfully! Check blended_output.jpg")


# ---------------------------------------------------
# Run Program
# ---------------------------------------------------
if __name__ == "__main__":
    main()
