# ImgOptimizer

A Python CLI tool to resize and optimize images using the Pillow library.

## Features

- Resizes images to a maximum width of 1080px (maintains aspect ratio)
- Converts all images to optimized JPEG format
- Saves optimized images in a separate folder
- Shows space savings summary

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Basic usage:
```bash
python imgoptimizer.py /path/to/images
```

With custom options:
```bash
python imgoptimizer.py /path/to/images --max-width 1920 --output MyOptimizedImages
```

### Arguments

- `source` (required): Source folder containing images to optimize
- `--max-width`: Maximum width in pixels (default: 1080)
- `--output`: Output folder name (default: Optimized)

### Example

```bash
python imgoptimizer.py ./photos
```

This will:
1. Process all images in the `./photos` folder
2. Resize them to max 1080px width
3. Convert to optimized JPEG
4. Save to `./photos/Optimized/`
5. Display a summary of space saved

## Supported Formats

- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)
- GIF (.gif)
- TIFF (.tiff)
- WebP (.webp)
