# VBench: Comprehensive Benchmark Suite for Video Generative Models

[![arXiv](https://img.shields.io/badge/arXiv-Paper-red)](https://arxiv.org/abs/2311.17982)
[![Project Page](https://img.shields.io/badge/Project-Website-blue)](https://vchitect.github.io/VBench-project/)
[![PyPI](https://img.shields.io/pypi/v/vbench)](https://pypi.org/project/vbench/)
[![License](https://img.shields.io/badge/License-Apache%202.0-green.svg)](LICENSE)

VBench is a comprehensive benchmark suite for evaluating video generative models. It provides a systematic, multi-dimensional evaluation framework that decomposes video generation quality into specific, hierarchical dimensions, each with tailored prompts and evaluation methods.

## Highlights

- **VBench**: 16 evaluation dimensions for text-to-video generation
- **VBench++**: Extended evaluation across multiple video generation tasks (IEEE TPAMI 2025)
- **VBench-2.0**: Advanced evaluation of intrinsic faithfulness, including commonsense, physics, human motion, and creative composition

## Evaluation Dimensions

### VBench (Original 16 Dimensions)

| Category | Dimensions |
|----------|-----------|
| **Video Quality** | Subject Consistency, Background Consistency, Temporal Flickering, Motion Smoothness, Dynamic Degree, Aesthetic Quality, Imaging Quality |
| **Video-Text Alignment** | Object Class, Multiple Objects, Human Action, Color, Spatial Relationship, Scene, Appearance Style, Temporal Style, Overall Consistency |

### VBench-2.0 (Advanced Dimensions)

| Category | Dimensions |
|----------|-----------|
| **Commonsense** | Thermodynmaics, Fluid Dynamics, Optics, Material Properties |
| **Physics** | Gravity, Collision, Object Permanence |
| **Human** | Anatomy, Motion Naturalness, Facial Expressions |
| **Composition** | Multi-object Interaction, Scene Composition, Creative Consistency |

## Installation

### From PyPI

```bash
pip install vbench
```

### From Source

```bash
git clone https://github.com/mma1226/VBench.git
cd VBench
pip install -e .
```

### Dependencies

```bash
pip install -r requirements.txt
```

## Quick Start

### Evaluate a Model on Standard Benchmark

```python
from vbench import VBench

bench = VBench(device="cuda")

# Evaluate on all dimensions
results = bench.evaluate(
    videos_path="path/to/generated/videos",
    dimension="all"
)

# Evaluate on specific dimensions
results = bench.evaluate(
    videos_path="path/to/generated/videos",
    dimension=["subject_consistency", "aesthetic_quality"]
)
```

### Evaluate Custom Videos

```python
from vbench import VBench

bench = VBench(device="cuda")

results = bench.evaluate(
    videos_path="path/to/your/videos",
    mode="custom_input",
    dimension=["imaging_quality", "motion_smoothness"]
)
```

### VBench-2.0 Evaluation

```python
from vbench2 import VBench2

bench = VBench2(device="cuda")

results = bench.evaluate(
    videos_path="path/to/generated/videos",
    dimension=["physics", "commonsense"]
)
```

## Project Structure

```
VBench/
├── vbench/                    # Core VBench evaluation library
│   ├── __init__.py
│   ├── evaluate.py            # Main evaluation pipeline
│   ├── dimensions/            # Evaluation dimension implementations
│   └── utils.py               # Utility functions
├── vbench2/                   # VBench-2.0 evaluation library
│   ├── __init__.py
│   ├── evaluate.py
│   └── dimensions/
├── prompts/                   # Evaluation prompt suites
│   ├── prompts_per_dimension/ # Dimension-specific prompt lists
│   └── README.md
├── scripts/                   # Evaluation scripts
├── setup.py
├── requirements.txt
└── README.md
```

## Supported Models

VBench maintains an active leaderboard evaluating 40+ video generation models, including:

- Sora, Kling, CogVideo, Gen-3, Pika, Runway, and many more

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

@article{huang2025vbench2,
    title={{VBench-2.0}: Advancing Video Generation Benchmark Suite for Intrinsic Faithfulness},
    author={Huang, Ziqi and Zhang, Fan and others},
    journal={arXiv preprint},
    year={2025}
}
```

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

This project is built upon the work of the [Vchitect](https://github.com/Vchitect) team. Special thanks to all contributors and the video generation research community.
