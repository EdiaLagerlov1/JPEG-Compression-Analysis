"""
Configuration Module
Central configuration for the JPEG analysis tool.
"""
import os
from pathlib import Path
from typing import List


class Config:
    """Configuration settings for JPEG compression analysis."""

    def __init__(self):
        """Initialize configuration with default or environment values."""
        # Input image path
        self.IMAGE_PATH = os.getenv(
            'JPEG_IMAGE_PATH',
            'input/sample.jpg'
        )

        # Output directory
        self.OUTPUT_DIR = os.getenv(
            'JPEG_OUTPUT_DIR',
            'output'
        )

        # Quality levels to test
        quality_env = os.getenv('JPEG_QUALITY_LEVELS', '10,30,50,70,90')
        self.QUALITY_LEVELS = self._parse_quality_levels(quality_env)

        # Visualization settings
        self.PLOT_DPI = int(os.getenv('JPEG_PLOT_DPI', '150'))
        self.HISTOGRAM_BINS = int(os.getenv('JPEG_HISTOGRAM_BINS', '50'))

    @staticmethod
    def _parse_quality_levels(quality_str: str) -> List[int]:
        """
        Parse comma-separated quality levels from string.

        Args:
            quality_str: Comma-separated quality values (e.g., "10,30,50")

        Returns:
            List of quality integers
        """
        try:
            levels = [int(q.strip()) for q in quality_str.split(',')]
            # Validate range
            for q in levels:
                if not 1 <= q <= 100:
                    raise ValueError(f"Quality must be 1-100, got {q}")
            return sorted(levels)
        except ValueError as e:
            raise ValueError(f"Invalid quality levels: {quality_str}") from e

    def validate(self):
        """
        Validate configuration settings.

        Raises:
            ValueError: If configuration is invalid
        """
        # Check image path
        if not Path(self.IMAGE_PATH).exists():
            raise ValueError(f"Image not found: {self.IMAGE_PATH}")

        # Check quality levels
        if not self.QUALITY_LEVELS:
            raise ValueError("At least one quality level must be specified")

        # Check DPI
        if self.PLOT_DPI < 50 or self.PLOT_DPI > 600:
            raise ValueError(f"DPI must be 50-600, got {self.PLOT_DPI}")

    def print_config(self):
        """Print current configuration."""
        print("Configuration:")
        print(f"  Image Path: {self.IMAGE_PATH}")
        print(f"  Output Dir: {self.OUTPUT_DIR}")
        print(f"  Quality Levels: {self.QUALITY_LEVELS}")
        print(f"  Plot DPI: {self.PLOT_DPI}")
        print()
