"""
Results Management Module
Handles saving and displaying analysis results.
"""
from pathlib import Path
from typing import List, Dict
import csv


class ResultsManager:
    """Manages result storage and display."""

    def __init__(self, output_dir: Path):
        """
        Initialize results manager.

        Args:
            output_dir: Directory to save results
        """
        self.output_dir = output_dir

    def save_results(self, results: List[Dict]):
        """
        Save results to CSV file.

        Args:
            results: List of result dictionaries
        """
        if not results:
            raise ValueError("No results to save")

        output_path = self.output_dir / "results.csv"

        # Define columns
        columns = [
            'quality',
            'file_size_kb',
            'mse',
            'compression_ratio'
        ]

        # Write CSV
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=columns)
            writer.writeheader()
            writer.writerows(results)

    def print_summary(self, results: List[Dict]):
        """
        Print formatted results table to console.

        Args:
            results: List of result dictionaries
        """
        print()
        print("=" * 80)
        print("RESULTS SUMMARY")
        print("=" * 80)
        print()

        # Print header
        header = (
            f"{'Q':>5} | "
            f"{'Size (KB)':>10} | "
            f"{'MSE':>10} | "
            f"{'Compression %':>15}"
        )
        print(header)
        print("-" * 60)

        # Print rows
        for r in results:
            row = (
                f"{r['quality']:>5} | "
                f"{r['file_size_kb']:>10.2f} | "
                f"{r['mse']:>10.2f} | "
                f"{r['compression_ratio']:>14.2f}%"
            )
            print(row)

        print("=" * 80)
        print()

        # Print recommendations
        self._print_recommendations(results)

    def _print_recommendations(self, results: List[Dict]):
        """
        Print quality recommendations based on metrics.

        Args:
            results: List of result dictionaries
        """
        print("RECOMMENDATIONS:")
        print("-" * 80)

        # Find quality with lowest MSE and smallest size
        best = min(results, key=lambda x: x['file_size_kb'])
        print(f"• Smallest file size: Q={best['quality']}")
        print(f"  (MSE={best['mse']:.2f}, Size={best['file_size_kb']:.2f} KB)")

        # Find best balance (around 50% compression with lowest MSE)
        balanced = [r for r in results if 40 <= r['compression_ratio'] <= 60]
        if balanced:
            best_balanced = min(balanced, key=lambda x: x['mse'])
            print(f"• Balanced quality/size: Q={best_balanced['quality']}")
            print(f"  (MSE={best_balanced['mse']:.2f}, "
                  f"Compression={best_balanced['compression_ratio']:.1f}%)")

        # Highest quality option
        highest = max(results, key=lambda x: x['quality'])
        print(f"• Highest quality tested: Q={highest['quality']}")
        print(f"  (MSE={highest['mse']:.2f}, "
              f"Size={highest['file_size_kb']:.2f} KB)")

        print("=" * 80)
