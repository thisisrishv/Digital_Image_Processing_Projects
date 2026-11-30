from PIL import Image

def nearest_neighbor_resize(img, new_width, new_height):
    original_width, original_height = img.size
    new_img = Image.new("RGB", (new_width, new_height))
    pixels_old = img.load()
    pixels_new = new_img.load()

    # Nearest Neighbor Scaling
    for y in range(new_height):
        for x in range(new_width):
            # Map new pixel to original coordinate
            old_x = int(x * original_width / new_width)
            old_y = int(y * original_height / new_height)
            pixels_new[x, y] = pixels_old[old_x, old_y]

    return new_img


def bilinear_resize(img, new_width, new_height):
    original_width, original_height = img.size
    new_img = Image.new("RGB", (new_width, new_height))
    pixels_old = img.load()
    pixels_new = new_img.load()

    # Bilinear Interpolation
    for y in range(new_height):
        for x in range(new_width):
            # Map new pixel to original coordinate (float)
            gx = x * (original_width / new_width)
            gy = y * (original_height / new_height)

            # floor values
            x0 = int(gx)
            y0 = int(gy)

            # ceil values but stay inside image
            x1 = min(x0 + 1, original_width - 1)
            y1 = min(y0 + 1, original_height - 1)

            # interpolation weights
            dx = gx - x0
            dy = gy - y0

            # Pixel values for 4 surrounding points
            p00 = pixels_old[x0, y0]
            p01 = pixels_old[x0, y1]
            p10 = pixels_old[x1, y0]
            p11 = pixels_old[x1, y1]

            # Bilinear interpolation formula
            r = (p00[0]*(1-dx)*(1-dy) + p10[0]*dx*(1-dy) +
                 p01[0]*(1-dx)*dy     + p11[0]*dx*dy)
            g = (p00[1]*(1-dx)*(1-dy) + p10[1]*dx*(1-dy) +
                 p01[1]*(1-dx)*dy     + p11[1]*dx*dy)
            b = (p00[2]*(1-dx)*(1-dy) + p10[2]*dx*(1-dy) +
                 p01[2]*(1-dx)*dy     + p11[2]*dx*dy)

            pixels_new[x, y] = (int(r), int(g), int(b))

    return new_img


if __name__ == "__main__":
    image_path = input("Enter image path: ")
    new_w = int(input("Enter new width: "))
    new_h = int(input("Enter new height: "))

    img = Image.open(image_path).convert("RGB")

    print("Resizing using nearest neighbor...")
    img_nn = nearest_neighbor_resize(img, new_w, new_h)
    img_nn.save("resized_nearest.jpg")
    print("Saved: resized_nearest.jpg")

    print("Resizing using bilinear interpolation...")
    img_bl = bilinear_resize(img, new_w, new_h)
    img_bl.save("resized_bilinear.jpg")
    print("Saved: resized_bilinear.jpg")

    print("Done ✅")
