"""Subject consistency evaluation dimension.

Measures whether the main subject maintains consistent appearance
throughout the generated video.
"""

import torch
from . import register_dimension


@register_dimension("subject_consistency")
def evaluate_subject_consistency(videos: list, device: torch.device) -> float:
    """Evaluate subject consistency across video frames.

    Uses DINO feature extraction to compare subject representations
    across frames and compute a consistency score.

    Args:
        videos: List of video tensors.
        device: Computation device.

    Returns:
        Average subject consistency score in [0, 1].
    """
    # TODO: Implement DINO-based subject consistency evaluation
    raise NotImplementedError(
        "Subject consistency evaluation requires DINO model weights. "
        "Please download the pretrained models first."
    )
