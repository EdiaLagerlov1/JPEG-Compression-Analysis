"""
JPEG Compression Analysis - Main Entry Point
Analyzes the relationship between JPEG quality and file size/error.
"""
import sys
from pathlib import Path
from typing import List

from config import Config
from compressor import ImageCompressor
from error_calculator import ErrorCalculator
from visualizer import Visualizer
from results_manager import ResultsManager


def validate_input(image_path: str) -> Path:
    """Validate that the input image exists and is readable."""
    path = Path(image_path)
    if not path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")
    if not path.is_file():
        raise ValueError(f"Path is not a file: {image_path}")
    return path


def print_header():
    """Print analysis header."""
    print("=" * 60)
    print("JPEG Compression Analysis")
    print("=" * 60)
    print()


def print_progress(current: int, total: int, quality: int):
    """Print progress for current quality level."""
    percentage = (current / total) * 100
    print(f"[{current}/{total}] Processing Q={quality}... ({percentage:.0f}%)")


def run_analysis(image_path: str, quality_levels: List[int], output_dir: str):
    """
    Run complete JPEG compression analysis.

    Args:
        image_path: Path to original image
        quality_levels: List of JPEG quality values to test
        output_dir: Directory for output files
    """
    print_header()

    # Validate input
    input_path = validate_input(image_path)
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Initialize components
    compressor = ImageCompressor(input_path, output_path)
    error_calc = ErrorCalculator()
    visualizer = Visualizer(output_path)
    results_mgr = ResultsManager(output_path)

    # Load original image
    print(f"Loading original image: {input_path.name}")
    original_img = compressor.load_original()
    original_size = input_path.stat().st_size
    print(f"Original size: {original_size / 1024:.2f} KB")
    print()

    # Process each quality level
    total = len(quality_levels)
    all_results = []

    for idx, quality in enumerate(quality_levels, 1):
        print_progress(idx, total, quality)

        # Compress image
        compressed_path = compressor.compress(quality)
        compressed_img = compressor.load_image(compressed_path)
        file_size = compressed_path.stat().st_size

        # Calculate errors
        mse = error_calc.calculate_mse(original_img, compressed_img)
        compression_ratio = error_calc.calculate_compression_ratio(
            original_size, file_size
        )

        # Generate histogram
        visualizer.plot_error_histogram(original_img, compressed_img, quality)

        # Store results
        result = {
            'quality': quality,
            'file_size_kb': file_size / 1024,
            'mse': mse,
            'compression_ratio': compression_ratio
        }
        all_results.append(result)

        print(f"  Size: {result['file_size_kb']:.2f} KB | "
              f"MSE: {result['mse']:.2f}")
        print()

    # Generate comparison visualizations
    print("Generating comparison charts...")
    visualizer.plot_quality_vs_metrics(all_results)

    # Save results table
    print("Saving results table...")
    results_mgr.save_results(all_results)
    results_mgr.print_summary(all_results)

    print()
    print("=" * 60)
    print(f"Analysis complete! Results saved to: {output_path}")
    print("=" * 60)


def main():
    """Main entry point."""
    config = Config()

    try:
        run_analysis(
            image_path=config.IMAGE_PATH,
            quality_levels=config.QUALITY_LEVELS,
            output_dir=config.OUTPUT_DIR
        )
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
