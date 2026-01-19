import argparse
from PIL import Image
from io import BytesIO
import os

def convert_image_format(input_path: str, output_path: str, input_format: str, output_format: str) -> bool:
    """
    Convert an image from one format to another.

    Args:
        input_path (str): The path to the input image.
        output_path (str): The path to save the converted image.
        input_format (str): The format of the input image (e.g., 'jpg', 'png', etc.).
        output_format (str): The format to convert the image to.

    Returns:
        bool: Whether the conversion was successful.

    Raises:
        ValueError: If the input or output formats are not supported.
        FileNotFoundError: If the input image does not exist.
        Exception: Any other exception that occurs during the conversion process.
    """

    try:
        # Open the input image
        with Image.open(input_path) as img:
            # Convert the image to bytes
            buffer = BytesIO()
            img.save(buffer, format=input_format)

            # Get the output file extension
            output_ext = os.path.splitext(output_path)[1][1:]

            # Save the converted image
            with open(output_path, 'wb') as f:
                f.write(buffer.getvalue())

        return True

    except ValueError as e:
        print(f"Unsupported input or output format: {e}")
        return False

    except FileNotFoundError as e:
        print(f"Input image not found: {e}")
        return False

    except Exception as e:
        print(f"An error occurred during conversion: {e}")
        return False


def main() -> None:
    """
    Main entry point for the script.
    """

    # Parse command-line arguments
    parser = argparse.ArgumentParser(description="Image format converter")
    parser.add_argument("-i", "--input", required=True, help="Path to the input image")
    parser.add_argument("-o", "--output", required=True, help="Path to save the converted image")
    parser.add_argument("-f", "--input_format", default="jpg", help="Format of the input image")
    parser.add_argument("-t", "--output_format", default="png", help="Format to convert the image to")

    args = parser.parse_args()

    # Convert the image
    if not convert_image_format(args.input, args.output, args.input_format, args.output_format):
        return

    print("Image conversion successful!")


if __name__ == "__main__":
    main()