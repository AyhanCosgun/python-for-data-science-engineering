import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from pathlib import Path


def ft_load_print(path: str) -> np.ndarray:
    """Loads an image from the specified path, prints its shape
    and returns it as a NumPy array and prints it."""

    if not isinstance(path, str) or not path:
        print("Error: path must be a non-empty string.")
        return np.array([])

    try:
        with Image.open(path) as img:
            img = img.convert('RGB')
            array = np.array(img)
            print(f"The shape of image is: {array.shape}")
            print(array)
            return array
    except Exception as e:
        print(f"Error: could not load image from path '{path}'.\n{e}")
        return np.array([])


def ft_invert(image: np.ndarray, save_path: Path) -> np.ndarray:
    """Inverts the color of the image received."""
    result = 255 - image
    plt.title("Inverted")
    plt.imshow(result)
    plt.savefig(save_path / "inverted_landscape.png",
                dpi=200, bbox_inches='tight')
    plt.show()
    return result


def ft_red(image: np.ndarray, save_path: Path) -> np.ndarray:
    """Extracts the red channel of the image."""
    result = image * np.array([1, 0, 0], dtype=np.uint8)
    plt.title("Red")
    plt.imshow(result)
    plt.savefig(save_path / "red_landscape.png",
                dpi=200, bbox_inches='tight')
    plt.show()
    return result


def ft_green(image: np.ndarray, save_path: Path) -> np.ndarray:
    """Extracts the green channel of the image."""
    result = image.copy()
    result[:, :, 0] = result[:, :, 0] - result[:, :, 0]
    result[:, :, 2] = result[:, :, 2] - result[:, :, 2]
    plt.title("Green")
    plt.imshow(result)
    plt.savefig(save_path / "green_landscape.png",
                dpi=200, bbox_inches='tight')
    plt.show()
    return result


def ft_blue(image: np.ndarray, save_path: Path) -> np.ndarray:
    """Extracts the blue channel of the image."""
    result = image.copy()
    result[:, :, 0] = 0
    result[:, :, 1] = 0
    plt.title("Blue")
    plt.imshow(result)
    plt.savefig(save_path / "blue_landscape.png",
                dpi=200, bbox_inches='tight')
    plt.show()
    return result


def ft_grey(image: np.ndarray, save_path: Path) -> np.ndarray:
    """Converts the image to grayscale."""
    grey = np.sum(image, axis=2) / 3
    result = image.copy()
    result[:, :, 0] = grey
    result[:, :, 1] = grey
    result[:, :, 2] = grey
    plt.title("Grey")
    plt.imshow(result)
    plt.savefig(save_path / "grey_landscape.png",
                dpi=200, bbox_inches='tight')
    plt.show()
    return result


def main():
    """
    Load, print, and apply various transformations to the landscape image.
    """
    images_dir_path = Path(__file__).parent / "images"
    lanscape = str(images_dir_path / "landscape.jpg")
    array = ft_load_print(lanscape)
    ft_invert(array, images_dir_path)
    ft_red(array, images_dir_path)
    ft_green(array, images_dir_path)
    ft_blue(array, images_dir_path)
    ft_grey(array, images_dir_path)
    print(ft_invert.__doc__)


if __name__ == "__main__":
    main()
