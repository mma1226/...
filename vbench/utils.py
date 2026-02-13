"""Utility functions for VBench evaluation."""

import os
import json
import glob
import logging
from typing import Optional

import torch

logger = logging.getLogger(__name__)

SUPPORTED_VIDEO_EXTENSIONS = {".mp4", ".avi", ".mov", ".mkv", ".webm"}


def load_videos(
    videos_path: str,
    max_videos: Optional[int] = None,
) -> list:
    """Load video files from a directory.

    Args:
        videos_path: Path to directory containing video files.
        max_videos: Maximum number of videos to load.

    Returns:
        List of video file paths.
    """
    if not os.path.exists(videos_path):
        raise FileNotFoundError(f"Videos path does not exist: {videos_path}")

    video_files = []
    for ext in SUPPORTED_VIDEO_EXTENSIONS:
        video_files.extend(glob.glob(os.path.join(videos_path, f"*{ext}")))

    video_files.sort()

    if max_videos is not None:
        video_files = video_files[:max_videos]

    logger.info("Found %d video files in %s", len(video_files), videos_path)
    return video_files


def save_results(results: dict, output_path: str) -> None:
    """Save evaluation results to a JSON file.

    Args:
        results: Dictionary of evaluation results.
        output_path: Path to save the JSON file.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w") as f:
        json.dump(results, f, indent=2)
    logger.info("Results saved to %s", output_path)


def read_prompt_list(prompt_file: str) -> list[dict]:
    """Read a prompt list from a JSON file.

    Args:
        prompt_file: Path to the prompt JSON file.

    Returns:
        List of prompt dictionaries.
    """
    with open(prompt_file) as f:
        prompts = json.load(f)
    return prompts
