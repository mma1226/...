"""Main evaluation pipeline for VBench."""

import os
import json
import logging
from typing import Optional, Union

import torch

from .dimensions import DIMENSION_REGISTRY
from .utils import load_videos, save_results

logger = logging.getLogger(__name__)

FULL_DIMENSION_LIST = [
    "subject_consistency",
    "background_consistency",
    "temporal_flickering",
    "motion_smoothness",
    "dynamic_degree",
    "aesthetic_quality",
    "imaging_quality",
    "object_class",
    "multiple_objects",
    "human_action",
    "color",
    "spatial_relationship",
    "scene",
    "appearance_style",
    "temporal_style",
    "overall_consistency",
]


class VBench:
    """VBench evaluation pipeline.

    Args:
        device: Device to run evaluation on (e.g., 'cuda', 'cpu').
        output_dir: Directory to save evaluation results.
    """

    def __init__(
        self,
        device: str = "cuda",
        output_dir: str = "evaluation_results",
    ):
        self.device = torch.device(device if torch.cuda.is_available() else "cpu")
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        logger.info("VBench initialized on device: %s", self.device)

    def evaluate(
        self,
        videos_path: str,
        dimension: Union[str, list] = "all",
        mode: str = "standard",
        prompt_file: Optional[str] = None,
    ) -> dict:
        """Run evaluation on generated videos.

        Args:
            videos_path: Path to directory containing generated videos.
            dimension: Dimension(s) to evaluate. Use 'all' for all dimensions.
            mode: Evaluation mode ('standard' or 'custom_input').
            prompt_file: Optional path to custom prompt file.

        Returns:
            Dictionary mapping dimension names to scores.
        """
        if dimension == "all":
            dimensions = FULL_DIMENSION_LIST
        elif isinstance(dimension, str):
            dimensions = [dimension]
        else:
            dimensions = dimension

        for dim in dimensions:
            if dim not in FULL_DIMENSION_LIST:
                raise ValueError(
                    f"Unknown dimension: {dim}. "
                    f"Available dimensions: {FULL_DIMENSION_LIST}"
                )

        logger.info("Evaluating dimensions: %s", dimensions)
        logger.info("Videos path: %s", videos_path)
        logger.info("Mode: %s", mode)

        videos = load_videos(videos_path)
        results = {}

        for dim in dimensions:
            logger.info("Evaluating: %s", dim)
            evaluator = DIMENSION_REGISTRY.get(dim)
            if evaluator is None:
                logger.warning("No evaluator registered for dimension: %s", dim)
                continue
            score = evaluator(videos, self.device)
            results[dim] = score
            logger.info("%s: %.4f", dim, score)

        output_path = os.path.join(self.output_dir, "eval_results.json")
        save_results(results, output_path)
        logger.info("Results saved to: %s", output_path)

        return results
