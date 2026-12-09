import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from pathlib import Path


def ft_load_wp(path: str) -> np.ndarray:
    """Loads an image from the specified path
    and returns it as a NumPy array without printing its shape."""

    if not isinstance(path, str) or not path:
        print("Error: path must be a non-empty string.")
        return np.array([])

    try:
        with Image.open(path) as img:
            img = img.convert('RGB')
            array = np.array(img)
            return array
    except Exception as e:
        print(f"Error: could not load image from path '{path}'.\n{e}")
        return np.array([])


def manual_transpose(image: np.ndarray) -> np.ndarray:
    """Return the transposed version of the image given as a 2D Numpy array."""
    if not isinstance(image, np.ndarray) or image.ndim != 2:
        raise ValueError("image must be a 2D NumPy array.")
    height, width = image.shape
    transposed = np.zeros((width, height), dtype=image.dtype)
    for y in range(height):
        for x in range(width):
            transposed[x, y] = image[y, x]

    return transposed


def crop_image(image: np.ndarray) -> np.ndarray:
    """Return a 400 by 400 single-channel crop of the image."""
    if not isinstance(image, np.ndarray) or image.ndim != 3:
        raise ValueError("image must be a three-dimensional NumPy array.")

    if image.shape[0] < 500 or image.shape[1] < 850:
        raise ValueError("image is too small for the selected zoom area.")

    return image[100:500, 450:850, 0:1]


def main():
    """Load, crop, print, and display the transposed animal image."""

    try:
        images_dir_path = Path(__file__).parent / "images"
        animal = str(images_dir_path / "animal.jpeg")
        image = ft_load_wp(animal)

        if image.size == 0:
            return

        cropped = crop_image(image)

        print(f"The shape of image is: {cropped.shape}")
        print(cropped)

        matrix_2d = cropped[:, :, 0]
        transposed = manual_transpose(matrix_2d)
        print(f"New shape after Transpose: {transposed.shape}")
        print(transposed)

        plt.imshow(transposed, cmap='gray')
        plt.tick_params(axis='both', labelsize=20)
        plt.savefig(images_dir_path / "transposed_animal.png", dpi=200,
                    bbox_inches='tight')
        print(f"Transposed image saved as: {images_dir_path / 'transposed_animal.png'}")
        plt.show()

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
