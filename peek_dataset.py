"""
Script to peek at random samples from the lmsys/lmsys-chat-1m dataset.
"""

from datasets import load_dataset
import random
import os
import argparse
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def peek_dataset(dataset_name="lmsys/lmsys-chat-1m", num_samples=100, seed=42, output_file=None):
    """
    Load a dataset and display random samples.

    Args:
        dataset_name: Name of the dataset to load
        num_samples: Number of random samples to display
        seed: Random seed for reproducibility
        output_file: Optional file path to write output to (None for stdout)
    """
    # Open output file if specified, otherwise use stdout
    if output_file:
        file_handle = open(output_file, 'w', encoding='utf-8')
        output = file_handle
    else:
        output = sys.stdout

    try:
        print(f"Loading dataset: {dataset_name}...", file=output)

        # Load the dataset
        dataset = load_dataset(dataset_name)

        # Get the train split (adjust if needed based on available splits)
        if 'train' in dataset:
            data = dataset['train']
        else:
            # Use the first available split
            split_name = list(dataset.keys())[0]
            data = dataset[split_name]
            print(f"Using split: {split_name}", file=output)

        print(f"Dataset size: {len(data)}", file=output)
        print(f"Columns: {data.column_names}", file=output)
        print("\n" + "="*80, file=output)
        print(f"Randomly sampling {num_samples} entries:", file=output)
        print("="*80 + "\n", file=output)

        # Set random seed for reproducibility
        random.seed(seed)

        # Get random indices
        total_samples = min(num_samples, len(data))
        random_indices = random.sample(range(len(data)), total_samples)

        # Display random samples
        for i, idx in enumerate(random_indices, 1):
            sample = data[idx]
            print(f"\n--- Sample {i}/{total_samples} (Index: {idx}) ---", file=output)
            for key, value in sample.items():
                # Truncate long values for readability (only when outputting to console)
                if output_file is None and isinstance(value, str) and len(value) > 500:
                    display_value = value[:500] + "... [truncated]"
                else:
                    display_value = value
                print(f"{key}: {display_value}", file=output)
            print("-" * 80, file=output)

        if output_file:
            print(f"\nOutput written to: {output_file}")

    finally:
        if output_file and file_handle:
            file_handle.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Peek at random samples from a HuggingFace dataset"
    )
    parser.add_argument(
        "--dataset",
        type=str,
        default="lmsys/lmsys-chat-1m",
        help="Name of the dataset to load (default: lmsys/lmsys-chat-1m)"
    )
    parser.add_argument(
        "--num-samples",
        type=int,
        default=100,
        help="Number of random samples to display (default: 100)"
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for reproducibility (default: 42)"
    )
    parser.add_argument(
        "--output-file",
        type=str,
        default=None,
        help="File path to write output to (default: print to console)"
    )

    args = parser.parse_args()

    peek_dataset(
        dataset_name=args.dataset,
        num_samples=args.num_samples,
        seed=args.seed,
        output_file=args.output_file
    )
