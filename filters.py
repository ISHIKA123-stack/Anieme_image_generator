# filters.py

from PIL import Image, ImageEnhance, ImageFilter

# Apply selected filters to the image
def apply_filters(image: Image.Image, filters: list) -> Image.Image:
    for f in filters:
        f = f.lower()

        if f == "grayscale":
            image = image.convert("L").convert("RGB")

        elif f == "blur":
            image = image.filter(ImageFilter.BLUR)

        elif f == "sharpen":
            image = image.filter(ImageFilter.SHARPEN)

        elif f == "contour":
            image = image.filter(ImageFilter.CONTOUR)

        elif f == "edge enhance":
            image = image.filter(ImageFilter.EDGE_ENHANCE)

        elif f == "brightness+":
            enhancer = ImageEnhance.Brightness(image)
            image = enhancer.enhance(1.5)

        elif f == "brightness-":
            enhancer = ImageEnhance.Brightness(image)
            image = enhancer.enhance(0.7)

        elif f == "contrast+":
            enhancer = ImageEnhance.Contrast(image)
            image = enhancer.enhance(1.5)

        elif f == "contrast-":
            enhancer = ImageEnhance.Contrast(image)
            image = enhancer.enhance(0.7)

    return image
