"""
Image Compression Module
Handles JPEG compression at different quality levels.
"""
from pathlib import Path
from typing import Union
import numpy as np
from PIL import Image


class ImageCompressor:
    """Handles image loading and JPEG compression operations."""

    def __init__(self, input_path: Path, output_dir: Path):
        """
        Initialize compressor.

        Args:
            input_path: Path to original image
            output_dir: Directory to save compressed images
        """
        self.input_path = input_path
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def load_original(self) -> np.ndarray:
        """
        Load the original image as numpy array.

        Returns:
            Image as numpy array (H, W, C)
        """
        return self.load_image(self.input_path)

    @staticmethod
    def load_image(path: Path) -> np.ndarray:
        """
        Load image from path as numpy array.

        Args:
            path: Path to image file

        Returns:
            Image as numpy array (H, W, C)
        """
        img = Image.open(path)
        # Convert to RGB if needed
        if img.mode != 'RGB':
            img = img.convert('RGB')
        return np.array(img)

    def compress(self, quality: int) -> Path:
        """
        Compress image to JPEG at specified quality level.

        Args:
            quality: JPEG quality factor (1-100)

        Returns:
            Path to compressed image file
        """
        if not 1 <= quality <= 100:
            raise ValueError(f"Quality must be 1-100, got {quality}")

        # Load original
        img = Image.open(self.input_path)
        if img.mode != 'RGB':
            img = img.convert('RGB')

        # Generate output filename
        output_path = self._get_output_path(quality)

        # Save with JPEG compression
        img.save(output_path, 'JPEG', quality=quality, optimize=True)

        return output_path

    def _get_output_path(self, quality: int) -> Path:
        """
        Generate output path for compressed image.

        Args:
            quality: JPEG quality factor

        Returns:
            Path for compressed image
        """
        stem = self.input_path.stem
        filename = f"{stem}_Q{quality:02d}.jpg"
        return self.output_dir / filename

    def get_file_size(self, path: Path) -> int:
        """
        Get file size in bytes.

        Args:
            path: Path to file

        Returns:
            File size in bytes
        """
        return path.stat().st_size
