from PIL import Image
import argparse
import os

# ASCII chars from dark to light
ASCII_CHARS = r"$@%8&#*/\|()1{}[]?-_+~<>i!lI;:,\"^`'. "


def resize_image(image, new_width=100):
    # Maintain aspect ratio (account for font squish factor)
    width, height = image.size
    aspect_ratio = height / width
    new_height = int(aspect_ratio * new_width * 0.55)  # 0.55 accounts for character height
    resized_image = image.resize((new_width, new_height))
    return resized_image

def grayscale(image):
    return image.convert("L")  # "L" = 8-bit pixels, black and white

def pixels_to_ascii(image):
    pixels = image.getdata()
    characters = "".join(ASCII_CHARS[pixel * len(ASCII_CHARS) // 256] for pixel in pixels)
    return characters

def convert_image_to_ascii(image_path, new_width=100):
    try:
        image = Image.open(image_path)
    except Exception as e:
        print(f"Error loading image: {e}")
        return

    image = resize_image(image, new_width)
    image = grayscale(image)

    ascii_str = pixels_to_ascii(image)
    img_width = image.width
    ascii_img = "\n".join(
        ascii_str[i:i+img_width] for i in range(0, len(ascii_str), img_width)
    )

    print(ascii_img)

    # Optional: Save to file
    with open("ascii_output.txt", "w") as f:
        f.write(ascii_img)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert images to ASCII art.")
    parser.add_argument("image_path", help="Path to the image file (e.g., static/cat.jpg)")
    parser.add_argument("--width", type=int, default=100, help="Width of the ASCII output")

    args = parser.parse_args()
    convert_image_to_ascii(args.image_path, args.width)
