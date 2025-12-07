#!/usr/bin/env python3
"""
ImgOptimizer - A CLI tool to resize and optimize images
"""
import argparse
import os
from pathlib import Path
from PIL import Image


def optimize_image(input_path, output_path, max_width=1080):
    """
    Resize and optimize a single image.
    
    Args:
        input_path: Path to the input image
        output_path: Path to save the optimized image
        max_width: Maximum width in pixels (default: 1080)
    
    Returns:
        tuple: (original_size, optimized_size) in bytes
    """
    try:
        with Image.open(input_path) as img:
            # Convert to RGB if necessary (handles PNG with transparency, etc.)
            if img.mode in ('RGBA', 'LA', 'P'):
                rgb_img = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                rgb_img.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
                img = rgb_img
            elif img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Resize if width exceeds max_width
            if img.width > max_width:
                ratio = max_width / img.width
                new_height = int(img.height * ratio)
                img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
            
            # Save as optimized JPEG
            img.save(output_path, 'JPEG', quality=85, optimize=True)
            
            # Get file sizes
            original_size = os.path.getsize(input_path)
            optimized_size = os.path.getsize(output_path)
            
            return original_size, optimized_size
    
    except Exception as e:
        print(f"Error processing {input_path}: {e}")
        return 0, 0


def main():
    parser = argparse.ArgumentParser(
        description='Optimize images by resizing and converting to JPEG format'
    )
    parser.add_argument(
        'source',
        type=str,
        help='Source folder containing images to optimize'
    )
    parser.add_argument(
        '--max-width',
        type=int,
        default=1080,
        help='Maximum width in pixels (default: 1080)'
    )
    parser.add_argument(
        '--output',
        type=str,
        default='Optimized',
        help='Output folder name (default: Optimized)'
    )
    
    args = parser.parse_args()
    
    # Validate source folder
    source_path = Path(args.source)
    if not source_path.exists():
        print(f"Error: Source folder '{args.source}' does not exist")
        return
    
    if not source_path.is_dir():
        print(f"Error: '{args.source}' is not a directory")
        return
    
    # Create output folder
    output_path = source_path / args.output
    output_path.mkdir(exist_ok=True)
    
    # Supported image extensions
    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.webp'}
    
    # Process images
    total_original_size = 0
    total_optimized_size = 0
    processed_count = 0
    
    print(f"Processing images from '{source_path}'...")
    print(f"Output folder: '{output_path}'")
    print(f"Max width: {args.max_width}px\n")
    
    for file_path in source_path.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in image_extensions:
            output_file = output_path / f"{file_path.stem}.jpg"
            
            print(f"Processing: {file_path.name}...", end=' ')
            
            original_size, optimized_size = optimize_image(
                file_path,
                output_file,
                args.max_width
            )
            
            if original_size > 0:
                total_original_size += original_size
                total_optimized_size += optimized_size
                processed_count += 1
                reduction = ((original_size - optimized_size) / original_size) * 100
                print(f"✓ ({reduction:.1f}% reduction)")
            else:
                print("✗ Failed")
    
    # Print summary
    print(f"\n{'='*50}")
    print(f"Summary:")
    print(f"{'='*50}")
    print(f"Images processed: {processed_count}")
    print(f"Original total size: {total_original_size / (1024*1024):.2f} MB")
    print(f"Optimized total size: {total_optimized_size / (1024*1024):.2f} MB")
    
    if total_original_size > 0:
        total_reduction = ((total_original_size - total_optimized_size) / total_original_size) * 100
        space_saved = (total_original_size - total_optimized_size) / (1024*1024)
        print(f"Space saved: {space_saved:.2f} MB")
        print(f"Reduced file size by {total_reduction:.1f}%")
    else:
        print("No images were processed")


if __name__ == '__main__':
    main()
