import numpy as np
from PIL import Image
from pathlib import Path


def ft_load(path: str) -> np.ndarray:
    """Loads an image from the specified path, prints its shape
    and returns it as a NumPy array."""

    if not isinstance(path, str) or not path:
        print("Error: path must be a non-empty string.")
        return np.array([])

    try:
        with Image.open(path) as img:
            img = img.convert('RGB')
            array = np.array(img)
            print(f"The shape of image is: {array.shape}")
            return array
    except Exception as e:
        print(f"Error: could not load image from path '{path}'.\n{e}")
        return np.array([])


def main():

    images_dir_path = Path(__file__).parent / "images"
    lanscape = str(images_dir_path / "landscape.jpg")
    print(ft_load(lanscape))


if __name__ == "__main__":
    main()
