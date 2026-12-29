"""
Fortis Automated Evaluation Harness

Purpose:
Submit evaluation questions to the local Fortis API
and record responses for analysis.
"""

import json
import time
from pathlib import Path

import requests


BASE_URL = "http://127.0.0.1:8757"

DATASET_PATH = Path("evaluation/datasets/soc_questions.json")


def load_dataset():
    """Load evaluation questions from the JSON dataset."""

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def main():
    questions = load_dataset()

    print("Fortis Evaluation Harness")
    print("-------------------------")
    print(f"Loaded {len(questions)} evaluation questions.")

    for question in questions:
        print(f"\nTest ID: {question['id']}")
        print(f"Question: {question['question']}")


if __name__ == "__main__":
    main()