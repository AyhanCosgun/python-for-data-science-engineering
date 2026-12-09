import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

from load_image import ft_load


def zoom_image(image: np.ndarray) -> np.ndarray:
    """Return a 400 by 400 single-channel crop of the image."""
    if not isinstance(image, np.ndarray) or image.ndim != 3:
        raise ValueError("image must be a three-dimensional NumPy array.")

    if image.shape[0] < 500 or image.shape[1] < 850:
        raise ValueError("image is too small for the selected zoom area.")

    return image[100:500, 450:850, 0:1]


def main():
    """Load, crop, print, and display the animal image."""

    try:
        images_dir_path = Path(__file__).parent / "images"
        animal = str(images_dir_path / "animal.jpeg")
        image = ft_load(animal)

        if image.size == 0:
            return

        print(image)

        zoomed = zoom_image(image)

        print(f"New shape after slicing: {zoomed.shape}")
        print(zoomed)

        plt.imshow(zoomed, cmap='gray')
        plt.tick_params(axis='both', labelsize=20)
        plt.savefig(images_dir_path / "zoomed_animal.png", dpi=200,
                    bbox_inches='tight')
        print(f"Zoomed image saved as: {images_dir_path / 'zoomed_animal.png'}")
        plt.show()

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
