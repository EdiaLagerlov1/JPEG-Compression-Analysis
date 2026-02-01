"""
Visualization Module
Creates charts and histograms for analysis results.
"""
from pathlib import Path
from typing import List, Dict
import numpy as np
import matplotlib.pyplot as plt
from error_calculator import ErrorCalculator


class Visualizer:
    """Handles all visualization tasks for the analysis."""

    def __init__(self, output_dir: Path):
        """
        Initialize visualizer.

        Args:
            output_dir: Directory to save visualizations
        """
        self.output_dir = output_dir
        self.error_calc = ErrorCalculator()

    def plot_error_histogram(
        self,
        original: np.ndarray,
        compressed: np.ndarray,
        quality: int
    ):
        """
        Plot histogram of squared errors.

        Args:
            original: Original image array
            compressed: Compressed image array
            quality: JPEG quality value
        """
        # Calculate squared errors
        squared_errors = self.error_calc.calculate_squared_errors(
            original, compressed
        )

        # Create histogram
        plt.figure(figsize=(10, 6))
        plt.hist(squared_errors.flatten(), bins=50, color='steelblue', edgecolor='black')
        plt.xlabel('Squared Error')
        plt.ylabel('Frequency (Number of Pixels)')
        plt.title(f'Error Distribution - Q={quality}')
        plt.grid(True, alpha=0.3)

        # Save
        output_path = self.output_dir / f"histogram_Q{quality:02d}.png"
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()

    def plot_quality_vs_metrics(self, results: List[Dict]):
        """
        Plot quality vs size and MSE on dual-axis chart.

        Args:
            results: List of result dictionaries
        """
        qualities = [r['quality'] for r in results]
        sizes = [r['file_size_kb'] for r in results]
        mses = [r['mse'] for r in results]

        fig, ax1 = plt.subplots(figsize=(12, 6))

        # Plot file size
        color1 = 'tab:blue'
        ax1.set_xlabel('Quality Factor (Q)')
        ax1.set_ylabel('File Size (KB)', color=color1)
        ax1.plot(qualities, sizes, 'o-', color=color1, linewidth=2, markersize=8)
        ax1.tick_params(axis='y', labelcolor=color1)
        ax1.grid(True, alpha=0.3)

        # Plot MSE on second axis
        ax2 = ax1.twinx()
        color2 = 'tab:red'
        ax2.set_ylabel('MSE', color=color2)
        ax2.plot(qualities, mses, 's-', color=color2, linewidth=2, markersize=8)
        ax2.tick_params(axis='y', labelcolor=color2)

        plt.title('Quality Factor vs File Size and MSE')
        fig.tight_layout()

        # Save
        output_path = self.output_dir / "quality_vs_metrics.png"
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()

