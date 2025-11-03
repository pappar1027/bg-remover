# Background Remover Script

A Python script to remove backgrounds from images (like remove.bg) and fill them with custom colors.

## 🌐 Web App Available!

**NEW**: Now includes a beautiful web interface! No command line needed.

**Quick Start:**
```bash
source venv/bin/activate
python app.py
# Visit http://localhost:5000
```

Or use the launcher script:
```bash
./start_server.sh
```

📖 **See [WEB_APP_GUIDE.md](WEB_APP_GUIDE.md) for complete web app documentation.**

---

## Installation

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install rembg Pillow onnxruntime
```

### Step 2: First Run (Model Download)

The first time you run the script, `rembg` will automatically download the AI model (~176 MB). This only happens once.

## Usage

### Command-Line Usage (Recommended)

#### Basic Examples

```bash
# Remove background (transparent output)
python background_remover.py ~/Downloads/input.jpg ~/Downloads/output.png

# Remove background and fill with white
python background_remover.py input.jpg output.png --fill-color "255,255,255"

# Remove background and fill with hex color
python background_remover.py input.jpg output.png --fill-color "#FF6B6B"
```

#### Alpha Matting for Hair/Edge Refinement 🎯

For better results with hair, fur, or complex edges, use **alpha matting**:

```bash
# Enable alpha matting (better quality, slower)
python background_remover.py input.jpg output.png --alpha-matting

# With background fill
python background_remover.py input.jpg output.png --alpha-matting --fill-color "255,255,255"
```

#### Dark Background + Dark Hair

When the background color is similar to hair color (e.g., dark background with dark hair):

```bash
# Aggressive settings for dark backgrounds
python background_remover.py input.jpg output.png --alpha-matting --bg-threshold 3 --fg-threshold 245 --erode-size 8

# With white background fill
python background_remover.py input.jpg output.png --alpha-matting --bg-threshold 3 --fg-threshold 245 --erode-size 8 --fill-color "255,255,255"
```

#### Fine-Tuning Parameters

```bash
# More aggressive background removal
python background_remover.py input.jpg output.png --alpha-matting --bg-threshold 5

# More aggressive foreground detection (better for light hair)
python background_remover.py input.jpg output.png --alpha-matting --fg-threshold 250

# Adjust edge smoothness
python background_remover.py input.jpg output.png --alpha-matting --erode-size 15

# Combine all parameters
python background_remover.py input.jpg output.png --alpha-matting --fg-threshold 250 --bg-threshold 5 --erode-size 12
```

**Parameter Guide:**
- `--fg-threshold` (0-255, default: 240): Higher = more aggressive at keeping foreground details like fine hair
- `--bg-threshold` (0-255, default: 10): Lower = more aggressive at removing background
- `--erode-size` (default: 10): Higher = smoother/softer edges, but may lose very fine details

**Get help:**
```bash
python background_remover.py --help
```

### Python API Usage

```python
from background_remover import BackgroundRemover

# Initialize with your image
remover = BackgroundRemover("your_image.jpg")

# Remove background (saves with transparency)
remover.remove("output_transparent.png")

# Remove background with alpha matting
remover.remove("output_transparent.png", alpha_matting=True)

# Remove background and fill with a color
remover.fill((255, 255, 255), "output_white_bg.png")
```

### Method 1: `remove(output_path=None, alpha_matting=False, ...)`

Removes the background and creates a transparent PNG.

```python
remover = BackgroundRemover("photo.jpg")
remover.remove("photo_no_bg.png")

# With alpha matting for better hair/edge refinement
remover.remove("photo_no_bg.png", alpha_matting=True)

# Fine-tune alpha matting parameters
remover.remove("photo_no_bg.png", 
               alpha_matting=True,
               alpha_matting_foreground_threshold=245,
               alpha_matting_background_threshold=5,
               alpha_matting_erode_size=12)
```

**Parameters:**
- `output_path` (optional): Where to save the image. If not provided, the image is not saved but returned.
- `alpha_matting` (bool, default: False): Enable alpha matting for better edge refinement
- `alpha_matting_foreground_threshold` (int, default: 240): Foreground threshold (0-255)
- `alpha_matting_background_threshold` (int, default: 10): Background threshold (0-255)
- `alpha_matting_erode_size` (int, default: 10): Erosion size for edge smoothing

**Returns:** PIL Image object with transparent background

### Method 2: `fill(color, output_path=None, alpha_matting=False, ...)`

Fills the transparent background with a solid color. Automatically calls `remove()` if not already done.

```python
remover = BackgroundRemover("photo.jpg")

# Using RGB tuple
remover.fill((255, 0, 0), "red_background.png")

# Using hex color
remover.fill("#00FF00", "green_background.png")

# With alpha matting
remover.fill((255, 255, 255), "white_bg.png", alpha_matting=True)
```

**Parameters:**
- `color`: RGB tuple like `(255, 255, 255)` or hex string like `"#FFFFFF"`
- `output_path` (optional): Where to save the image
- `alpha_matting` (bool, default: False): Enable alpha matting for better edge refinement
- Alpha matting parameters (same as `remove()` method)

**Returns:** PIL Image object with colored background

### Advanced Examples

```python
# Example 1: Save multiple versions
remover = BackgroundRemover("portrait.jpg")
transparent = remover.remove("transparent.png")
white_bg = remover.fill((255, 255, 255), "white_bg.jpg")
blue_bg = remover.fill("#4A90E2", "blue_bg.jpg")

# Example 2: Process without saving to disk
remover = BackgroundRemover("image.jpg")
img = remover.remove()  # Returns PIL Image
img.show()  # Display the image

# Example 3: Direct fill (skips explicit remove() call)
remover = BackgroundRemover("photo.jpg")
remover.fill("#FFE5B4", "peach_background.png")
```

## How It Works

1. **Background Removal**: Uses the `rembg` library which implements U²-Net (U square net), a deep learning model specifically trained for salient object detection and background removal.

2. **Image Processing**: 
   - Original image is loaded using PIL (Pillow)
   - Image is converted to bytes and passed to rembg
   - rembg processes the image and returns PNG with alpha channel
   - Result is converted back to PIL Image

3. **Color Filling**:
   - Creates a new RGB image with the specified color
   - Pastes the transparent image on top using alpha channel as mask
   - Preserves all foreground details while replacing transparent areas

## Technical Details

- **Input formats**: Supports all common image formats (JPG, PNG, BMP, TIFF, etc.)
- **Output**: PNG for transparency, any format for colored backgrounds
- **Model**: Uses U²-Net trained on diverse datasets
- **Processing time**: 
  - Standard mode: ~2-5 seconds per image
  - With alpha matting: ~5-15 seconds per image (better quality for hair/edges)
- **Alpha Matting**: Advanced technique using trimap estimation and matting algorithms for refined edge detection, especially useful for hair, fur, and semi-transparent objects

## Common Colors (RGB)

- White: `(255, 255, 255)` or `"#FFFFFF"`
- Black: `(0, 0, 0)` or `"#000000"`
- Red: `(255, 0, 0)` or `"#FF0000"`
- Green: `(0, 255, 0)` or `"#00FF00"`
- Blue: `(0, 0, 255)` or `"#0000FF"`
- Gray: `(128, 128, 128)` or `"#808080"`
- Light Blue: `(135, 206, 250)` or `"#87CEFA"`

## Troubleshooting

**Error: No such file or directory**
- Make sure your input image path is correct
- Use absolute paths if relative paths don't work
- Use `~` for home directory: `~/Downloads/image.jpg`

**Slow first run**
- The model needs to download on first use (~176 MB)
- Subsequent runs will be much faster

**Memory issues with large images**
- Try resizing your image before processing
- Close other applications to free up RAM

**Hair/edges not clean or dark background mixed with hair**
- Enable alpha matting: `--alpha-matting`
- For dark backgrounds: `--bg-threshold 3 --fg-threshold 245`
- For light/white backgrounds: `--bg-threshold 15 --fg-threshold 240`
- Adjust edge smoothness: `--erode-size 8` (less smooth) to `15` (more smooth)

**Too much of the subject is being removed**
- Increase foreground threshold: `--fg-threshold 250` or `255`
- Decrease erosion: `--erode-size 5`

**Background remnants remain**
- Lower background threshold: `--bg-threshold 3` or even `1`
- Enable alpha matting if not already: `--alpha-matting`

## Quick Start Example

```bash
# Basic transparent background
python background_remover.py ~/Downloads/photo.jpg ~/Downloads/output.png

# With alpha matting for better hair edges
python background_remover.py ~/Downloads/photo.jpg ~/Downloads/output.png --alpha-matting

# With white background and alpha matting
python background_remover.py ~/Downloads/photo.jpg ~/Downloads/output.png --alpha-matting --fill-color "255,255,255"
```

