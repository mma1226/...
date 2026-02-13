"""Main evaluation pipeline for VBench-2.0."""

import os
import json
import logging
from typing import Optional, Union

import torch

from .dimensions import DIMENSION_REGISTRY_V2
from vbench.utils import load_videos, save_results

logger = logging.getLogger(__name__)

VBENCH2_DIMENSION_LIST = [
    # Commonsense
    "thermodynamics",
    "fluid_dynamics",
    "optics",
    "material_properties",
    # Physics
    "gravity",
    "collision",
    "object_permanence",
    # Human
    "anatomy",
    "motion_naturalness",
    "facial_expressions",
    # Composition
    "multi_object_interaction",
    "scene_composition",
    "creative_consistency",
]


class VBench2:
    """VBench-2.0 evaluation pipeline for intrinsic faithfulness.

    Extends VBench with advanced evaluation dimensions focusing on
    commonsense reasoning, physics simulation, human motion, and
    creative composition.

    Args:
        device: Device to run evaluation on.
        output_dir: Directory to save evaluation results.
    """

    def __init__(
        self,
        device: str = "cuda",
        output_dir: str = "evaluation_results_v2",
    ):
        self.device = torch.device(device if torch.cuda.is_available() else "cpu")
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        logger.info("VBench-2.0 initialized on device: %s", self.device)

    def evaluate(
        self,
        videos_path: str,
        dimension: Union[str, list] = "all",
        prompt_file: Optional[str] = None,
    ) -> dict:
        """Run VBench-2.0 evaluation.

        Args:
            videos_path: Path to directory containing generated videos.
            dimension: Dimension(s) to evaluate. Use 'all' for all dimensions,
                or a category name like 'physics', 'commonsense'.
            prompt_file: Optional path to custom prompt file.

        Returns:
            Dictionary mapping dimension names to scores.
        """
        category_map = {
            "commonsense": [
                "thermodynamics",
                "fluid_dynamics",
                "optics",
                "material_properties",
            ],
            "physics": ["gravity", "collision", "object_permanence"],
            "human": ["anatomy", "motion_naturalness", "facial_expressions"],
            "composition": [
                "multi_object_interaction",
                "scene_composition",
                "creative_consistency",
            ],
        }

        if dimension == "all":
            dimensions = VBENCH2_DIMENSION_LIST
        elif isinstance(dimension, str) and dimension in category_map:
            dimensions = category_map[dimension]
        elif isinstance(dimension, str):
            dimensions = [dimension]
        else:
            dimensions = dimension

        for dim in dimensions:
            if dim not in VBENCH2_DIMENSION_LIST:
                raise ValueError(
                    f"Unknown VBench-2.0 dimension: {dim}. "
                    f"Available: {VBENCH2_DIMENSION_LIST}"
                )

        logger.info("VBench-2.0 evaluating dimensions: %s", dimensions)

        videos = load_videos(videos_path)
        results = {}

        for dim in dimensions:
            logger.info("Evaluating: %s", dim)
            evaluator = DIMENSION_REGISTRY_V2.get(dim)
            if evaluator is None:
                logger.warning("No evaluator registered for dimension: %s", dim)
                continue
            score = evaluator(videos, self.device)
            results[dim] = score
            logger.info("%s: %.4f", dim, score)

        output_path = os.path.join(self.output_dir, "eval_results_v2.json")
        save_results(results, output_path)

        return results
