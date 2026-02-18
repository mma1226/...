# VBench: Comprehensive Benchmark Suite for Video Generative Models

[![arXiv](https://img.shields.io/badge/arXiv-Paper-red)](https://arxiv.org/abs/2311.17982)
[![Project Page](https://img.shields.io/badge/Project-Website-blue)](https://vchitect.github.io/VBench-project/)
[![PyPI](https://img.shields.io/pypi/v/vbench)](https://pypi.org/project/vbench/)
[![License](https://img.shields.io/badge/License-Apache%202.0-green.svg)](LICENSE)

This repository provides a runner and CLI wrapper around the upstream [Vchitect/VBench](https://github.com/Vchitect/VBench) packages for evaluating video generative models.

## Installation

```bash
pip install -r requirements.txt
```

Or install as a package:

```bash
pip install -e .
```

This installs the upstream `vbench` and `vbench2` packages along with a `vbench-run` CLI.

### GPU Support

VBench requires PyTorch with CUDA. Install the appropriate version for your system:

```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

### Additional Dependencies

Some dimensions require `detectron2`:

```bash
pip install 'git+https://github.com/facebookresearch/detectron2.git'
```

## Quick Start

### Python API (VBench v1)

```python
import torch
from vbench import VBench

device = torch.device("cuda")
my_vbench = VBench(device, "path/to/VBench_full_info.json", "./results/")

# Evaluate specific dimensions on your videos
my_vbench.evaluate(
    videos_path="path/to/generated/videos/",
    name="my_model",
    dimension_list=["subject_consistency", "aesthetic_quality"],
    mode="custom_input",
)
```

### Python API (VBench-2.0)

```python
import torch
from vbench2 import VBench2

device = torch.device("cuda")
my_vbench2 = VBench2(device, "path/to/VBench2_full_info.json", "./results_v2/")

my_vbench2.evaluate(
    videos_path="path/to/generated/videos/",
    name="my_model",
    dimension_list=["Human_Anatomy", "Mechanics"],
    mode="custom_input",
)
```

### CLI

```bash
# VBench v1 - evaluate specific dimensions
vbench-run v1 --videos_path ./my_videos/ --dimension subject_consistency aesthetic_quality

# VBench v1 - evaluate all dimensions
vbench-run v1 --videos_path ./my_videos/ --dimension all

# VBench-2.0
vbench-run v2 --videos_path ./my_videos/ --dimension Human_Anatomy Mechanics

# Use CPU
vbench-run v1 --videos_path ./my_videos/ --dimension aesthetic_quality --device cpu

# Custom prompts
vbench-run v1 --videos_path ./my_videos/ --prompt_file prompts.json --dimension subject_consistency

# Verbose output
vbench-run v1 --videos_path ./my_videos/ --dimension all --verbose
```

You can also use the upstream CLI directly:

```bash
# Upstream VBench CLI (installed with pip install vbench)
vbench evaluate --videos_path ./my_videos/ --dimension subject_consistency --mode custom_input

# Upstream VBench-2.0 CLI (installed with pip install vbench2)
vbench2 evaluate --videos_path ./my_videos/ --dimension Human_Anatomy --mode custom_input
```

## VBench v1 Dimensions (16)

| Category | Dimensions |
|----------|-----------|
| **Video Quality** | subject_consistency, background_consistency, temporal_flickering, motion_smoothness, dynamic_degree, aesthetic_quality, imaging_quality |
| **Video-Text Alignment** | object_class, multiple_objects, human_action, color, spatial_relationship, scene, appearance_style, temporal_style, overall_consistency |

## VBench-2.0 Dimensions (18)

| Category | Dimensions |
|----------|-----------|
| **Human** | Human_Anatomy, Human_Identity, Human_Clothes, Human_Interaction |
| **Composition** | Composition, Complex_Landscape, Complex_Plot, Diversity |
| **Motion** | Dynamic_Spatial_Relationship, Dynamic_Attribute, Motion_Order_Understanding, Camera_Motion, Motion_Rationality |
| **Physics** | Mechanics, Thermotics, Material |
| **Consistency** | Instance_Preservation, Multi-View_Consistency |

## Project Structure

```
VBench/
├── scripts/                   # CLI wrapper
│   └── run_evaluation.py      # vbench-run entry point
├── prompts/                   # Evaluation prompt suites
│   └── prompts_per_dimension/
├── setup.py
├── requirements.txt
└── README.md
```

## Citation

If you use VBench in your research, please cite:

```bibtex
@inproceedings{huang2024vbench,
    title={{VBench}: Comprehensive Benchmark Suite for Video Generative Models},
    author={Huang, Ziqi and He, Yinan and Yu, Jiashuo and Zhang, Fan and Si, Chenyang and Jiang, Yuming and Zhang, Yuanhan and Wu, Tianxing and Jin, Qingyang and Chanber, Nattapol and others},
    booktitle={Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition},
    year={2024}
}

@article{huang2024vbenchpp,
    title={{VBench++}: Comprehensive and Versatile Benchmark Suite for Video Generative Models},
    author={Huang, Ziqi and He, Yinan and Yu, Jiashuo and Zhang, Fan and Si, Chenyang and Jiang, Yuming and Zhang, Yuanhan and Wu, Tianxing and Jin, Qingyang and Chanber, Nattapol and others},
    journal={IEEE Transactions on Pattern Analysis and Machine Intelligence},
    year={2025}
}
```

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

This project wraps the upstream [Vchitect/VBench](https://github.com/Vchitect/VBench) packages. All evaluation logic and pretrained models are provided by the upstream project.
