"""
Error Calculation Module
Calculates MSE and compression metrics.
"""
import numpy as np


class ErrorCalculator:
    """Calculates error metrics between original and compressed images."""

    @staticmethod
    def calculate_mse(original: np.ndarray, compressed: np.ndarray) -> float:
        """
        Calculate Mean Squared Error between two images.

        Args:
            original: Original image array (H, W, C)
            compressed: Compressed image array (H, W, C)

        Returns:
            MSE value
        """
        if original.shape != compressed.shape:
            raise ValueError(
                f"Image shapes must match: {original.shape} vs {compressed.shape}"
            )

        # Calculate squared differences
        squared_diff = (original.astype(np.float64) - compressed.astype(np.float64)) ** 2

        # Return mean
        return np.mean(squared_diff)

    @staticmethod
    def calculate_compression_ratio(
        original_size: int,
        compressed_size: int
    ) -> float:
        """
        Calculate compression ratio as percentage reduction.

        Args:
            original_size: Original file size in bytes
            compressed_size: Compressed file size in bytes

        Returns:
            Compression ratio as percentage (0-100)
        """
        if original_size == 0:
            raise ValueError("Original size cannot be zero")

        reduction = (original_size - compressed_size) / original_size
        return reduction * 100

    @staticmethod
    def calculate_squared_errors(
        original: np.ndarray,
        compressed: np.ndarray
    ) -> np.ndarray:
        """
        Calculate squared error for each pixel.

        Args:
            original: Original image array (H, W, C)
            compressed: Compressed image array (H, W, C)

        Returns:
            Squared errors array (H, W)
        """
        if original.shape != compressed.shape:
            raise ValueError(
                f"Image shapes must match: {original.shape} vs {compressed.shape}"
            )

        # Calculate per-pixel squared error
        diff = original.astype(np.float64) - compressed.astype(np.float64)
        squared_diff = diff ** 2

        # Sum across color channels
        return np.sum(squared_diff, axis=2)
