"""
Background Remover Script
Removes background from images and optionally fills with a solid color.
"""

from PIL import Image
from rembg import remove
import io
import argparse
import os


class BackgroundRemover:
    """
    A class to handle background removal and color filling for images.
    """
    
    def __init__(self, image_path):
        """
        Initialize with an image path.
        
        Args:
            image_path (str): Path to the input image
        """
        self.image_path = image_path
        self.original_image = Image.open(image_path)
        self.image_no_bg = None
        
    def remove(self, output_path=None, alpha_matting=False, alpha_matting_foreground_threshold=240,
               alpha_matting_background_threshold=10, alpha_matting_erode_size=10):
        """
        Remove the background from the image.
        
        Args:
            output_path (str, optional): Path to save the output image. 
                                        If None, doesn't save to disk.
            alpha_matting (bool): Enable alpha matting for better edge refinement (especially for hair).
                                 Default: False (faster but less refined)
            alpha_matting_foreground_threshold (int): Foreground threshold for alpha matting (0-255).
                                                     Higher = more aggressive foreground detection.
                                                     Default: 240
            alpha_matting_background_threshold (int): Background threshold for alpha matting (0-255).
                                                     Lower = more aggressive background removal.
                                                     Default: 10
            alpha_matting_erode_size (int): Erosion size for alpha matting.
                                           Higher = smoother edges but may lose fine details.
                                           Default: 10
        
        Returns:
            PIL.Image: Image with transparent background
        """
        print(f"Removing background from {self.image_path}...")
        if alpha_matting:
            print("  → Using alpha matting for refined edges (this may take longer)...")
        
        # Convert image to bytes
        img_byte_arr = io.BytesIO()
        self.original_image.save(img_byte_arr, format=self.original_image.format or 'PNG')
        img_byte_arr = img_byte_arr.getvalue()
        
        # Remove background using rembg with optional alpha matting
        output_bytes = remove(
            img_byte_arr,
            alpha_matting=alpha_matting,
            alpha_matting_foreground_threshold=alpha_matting_foreground_threshold,
            alpha_matting_background_threshold=alpha_matting_background_threshold,
            alpha_matting_erode_size=alpha_matting_erode_size
        )
        
        # Convert back to PIL Image
        self.image_no_bg = Image.open(io.BytesIO(output_bytes))
        
        # Save if output path is provided
        if output_path:
            self.image_no_bg.save(output_path)
            print(f"Saved image with transparent background to {output_path}")
        
        return self.image_no_bg
    
    def fill(self, color, output_path=None, alpha_matting=False, 
             alpha_matting_foreground_threshold=240, alpha_matting_background_threshold=10,
             alpha_matting_erode_size=10):
        """
        Fill the transparent background with a solid color.
        
        Args:
            color (tuple or str): RGB tuple like (255, 255, 255) or hex string like '#FFFFFF'
            output_path (str, optional): Path to save the output image.
                                        If None, doesn't save to disk.
            alpha_matting (bool): Enable alpha matting for better edge refinement.
            alpha_matting_foreground_threshold (int): Foreground threshold (0-255).
            alpha_matting_background_threshold (int): Background threshold (0-255).
            alpha_matting_erode_size (int): Erosion size for matting.
        
        Returns:
            PIL.Image: Image with colored background
        """
        # First remove background if not already done
        if self.image_no_bg is None:
            print("Background not yet removed. Removing now...")
            self.remove(
                alpha_matting=alpha_matting,
                alpha_matting_foreground_threshold=alpha_matting_foreground_threshold,
                alpha_matting_background_threshold=alpha_matting_background_threshold,
                alpha_matting_erode_size=alpha_matting_erode_size
            )
        
        # Convert hex color to RGB if needed
        if isinstance(color, str):
            color = self._hex_to_rgb(color)
        
        print(f"Filling background with color {color}...")
        
        # Create a new image with the specified background color
        background = Image.new('RGB', self.image_no_bg.size, color)
        
        # Paste the image with no background onto the colored background
        # The alpha channel is used as mask for transparency
        if self.image_no_bg.mode == 'RGBA':
            background.paste(self.image_no_bg, (0, 0), self.image_no_bg)
        else:
            background.paste(self.image_no_bg, (0, 0))
        
        # Save if output path is provided
        if output_path:
            background.save(output_path)
            print(f"Saved image with colored background to {output_path}")
        
        return background
    
    @staticmethod
    def _hex_to_rgb(hex_color):
        """
        Convert hex color string to RGB tuple.
        
        Args:
            hex_color (str): Hex color like '#FFFFFF' or 'FFFFFF'
        
        Returns:
            tuple: RGB values (r, g, b)
        """
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def main():
    """
    Main function to handle command-line arguments and process images.
    """
    parser = argparse.ArgumentParser(
        description='Remove background from images and optionally fill with a solid color.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic transparent background
  python background_remover.py input.jpg output.png

  # With white background
  python background_remover.py input.jpg output.png --fill-color "255,255,255"

  # With alpha matting for better hair/edge refinement
  python background_remover.py input.jpg output.png --alpha-matting

  # Advanced: Fine-tune alpha matting parameters
  python background_remover.py input.jpg output.png --alpha-matting --fg-threshold 250 --bg-threshold 5
        """
    )
    parser.add_argument(
        'input_path',
        type=str,
        help='Path to the input image (e.g., ~/Downloads/image.jpg)'
    )
    parser.add_argument(
        'output_path',
        type=str,
        help='Path to save the output image (e.g., ~/Downloads/output.png)'
    )
    parser.add_argument(
        '--fill-color',
        type=str,
        default=None,
        help='Fill background with color (RGB tuple like "255,255,255" or hex like "#FFFFFF"). If not provided, background will be transparent.'
    )
    parser.add_argument(
        '--alpha-matting',
        action='store_true',
        help='Enable alpha matting for better edge refinement, especially for hair (slower but higher quality)'
    )
    parser.add_argument(
        '--fg-threshold',
        type=int,
        default=240,
        help='Foreground threshold for alpha matting (0-255). Higher = more aggressive foreground detection. Default: 240'
    )
    parser.add_argument(
        '--bg-threshold',
        type=int,
        default=10,
        help='Background threshold for alpha matting (0-255). Lower = more aggressive background removal. Default: 10'
    )
    parser.add_argument(
        '--erode-size',
        type=int,
        default=10,
        help='Erosion size for alpha matting. Higher = smoother edges but may lose fine details. Default: 10'
    )
    
    args = parser.parse_args()
    
    # Expand ~ to full home directory path
    input_path = os.path.expanduser(args.input_path)
    output_path = os.path.expanduser(args.output_path)
    
    # Check if input file exists
    if not os.path.exists(input_path):
        print(f"Error: Input file '{input_path}' does not exist.")
        return
    
    # Create BackgroundRemover instance
    remover = BackgroundRemover(input_path)
    
    # Process based on whether fill color is provided
    if args.fill_color:
        # Parse color
        if args.fill_color.startswith('#'):
            # Hex color
            color = args.fill_color
        else:
            # RGB tuple
            try:
                color = tuple(int(x.strip()) for x in args.fill_color.split(','))
                if len(color) != 3:
                    raise ValueError
            except (ValueError, AttributeError):
                print(f"Error: Invalid color format '{args.fill_color}'. Use RGB like '255,255,255' or hex like '#FFFFFF'")
                return
        
        print(f"\n=== Removing background and filling with color {color} ===")
        remover.fill(
            color, 
            output_path,
            alpha_matting=args.alpha_matting,
            alpha_matting_foreground_threshold=args.fg_threshold,
            alpha_matting_background_threshold=args.bg_threshold,
            alpha_matting_erode_size=args.erode_size
        )
    else:
        print(f"\n=== Removing background (transparent) ===")
        remover.remove(
            output_path,
            alpha_matting=args.alpha_matting,
            alpha_matting_foreground_threshold=args.fg_threshold,
            alpha_matting_background_threshold=args.bg_threshold,
            alpha_matting_erode_size=args.erode_size
        )
    
    print("\n✓ Processing completed!")


if __name__ == "__main__":
    main()

