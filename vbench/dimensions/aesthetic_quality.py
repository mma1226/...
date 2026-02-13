"""Aesthetic quality evaluation dimension.

Measures the aesthetic appeal of generated video frames using
the LAION aesthetic predictor.
"""

import torch
from . import register_dimension


@register_dimension("aesthetic_quality")
def evaluate_aesthetic_quality(videos: list, device: torch.device) -> float:
    """Evaluate aesthetic quality of video frames.

    Uses the LAION aesthetic predictor to score visual appeal
    of sampled frames from each video.

    Args:
        videos: List of video tensors.
        device: Computation device.

    Returns:
        Average aesthetic quality score.
    """
    # TODO: Implement LAION aesthetic predictor evaluation
    raise NotImplementedError(
        "Aesthetic quality evaluation requires LAION aesthetic predictor weights. "
        "Please download the pretrained models first."
    )
