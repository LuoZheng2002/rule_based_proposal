"""
Script to download the first N samples from the lmsys/lmsys-chat-1m dataset.
"""

from datasets import load_dataset
import json
import os
import argparse
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def download_dataset(dataset_name="lmsys/lmsys-chat-1m", num_samples=1000, output_file="dataset_samples.json"):
    """
    Load a dataset and save the first N samples to a file.

    Args:
        dataset_name: Name of the dataset to load
        num_samples: Number of samples to download (default: 1000)
        output_file: File path to save the samples to
    """
    print(f"Loading dataset: {dataset_name}...")

    # Load the dataset with streaming to avoid downloading the entire dataset
    dataset = load_dataset(dataset_name, streaming=True)

    # Get the train split (adjust if needed based on available splits)
    if 'train' in dataset:
        data = dataset['train']
    else:
        # Use the first available split
        split_name = list(dataset.keys())[0]
        data = dataset[split_name]
        print(f"Using split: {split_name}")

    print(f"Downloading first {num_samples} samples...")

    # Collect the first N samples with index field at the beginning
    samples = []
    for i, sample in enumerate(data):
        if i >= num_samples:
            break
        sample.pop("openai_moderation", None)
        sample = {"index": i, **sample}
        samples.append(sample)
        if (i + 1) % 100 == 0:
            print(f"Downloaded {i + 1}/{num_samples} samples...")

    print(f"Downloaded {len(samples)} samples total.")

    # Save to file
    print(f"Saving to {output_file}...")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(samples, f, ensure_ascii=False, indent=2)

    print(f"Successfully saved {len(samples)} samples to {output_file}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Download samples from a HuggingFace dataset"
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
        default=1000,
        help="Number of samples to download (default: 1000)"
    )
    parser.add_argument(
        "--output-file",
        type=str,
        default="dataset_samples.json",
        help="File path to save samples to (default: dataset_samples.json)"
    )

    args = parser.parse_args()

    download_dataset(
        dataset_name=args.dataset,
        num_samples=args.num_samples,
        output_file=args.output_file
    )
