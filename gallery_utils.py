import os
from PIL import Image
import glob
import shutil
# Folder where all gallery images will be stored
GALLERY_DIR = "gallery"

# Ensure gallery folder exists
os.makedirs(GALLERY_DIR, exist_ok=True)

def save_to_gallery(image: Image.Image, filename: str) -> str:
    """
    Save a PIL image to the gallery directory.
    """
    filepath = os.path.join(GALLERY_DIR, filename)
    image.save(filepath)
    return filepath

def load_gallery_images() -> list:
    """
    Load all image paths from the gallery directory.
    Returns a list of file paths.
    """
    image_paths = glob.glob(os.path.join(GALLERY_DIR, "*.*"))
    image_paths.sort(key=os.path.getmtime, reverse=True)  # Latest first
    return image_paths

def delete_from_gallery(filename: str) -> bool:
    """
    Delete an image file from the gallery.
    """
    filepath = os.path.join(GALLERY_DIR, filename)
    if os.path.exists(filepath):
        os.remove(filepath)
        return True
    return False

def clear_gallery():
    """
    Delete all images in the gallery folder (used for reset/cleanup).
    """
    shutil.rmtree(GALLERY_DIR)
    os.makedirs(GALLERY_DIR, exist_ok=True)


