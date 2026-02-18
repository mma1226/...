"""Command-line interface for running VBench evaluations using the upstream package."""

import argparse
import logging
import os

import torch

logger = logging.getLogger(__name__)

VBENCH_DIMENSIONS = [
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

VBENCH2_DIMENSIONS = [
    "Human_Anatomy",
    "Human_Identity",
    "Human_Clothes",
    "Diversity",
    "Composition",
    "Dynamic_Spatial_Relationship",
    "Dynamic_Attribute",
    "Motion_Order_Understanding",
    "Human_Interaction",
    "Complex_Landscape",
    "Complex_Plot",
    "Camera_Motion",
    "Motion_Rationality",
    "Instance_Preservation",
    "Mechanics",
    "Thermotics",
    "Material",
    "Multi-View_Consistency",
]


def run_vbench(args):
    """Run VBench v1 evaluation."""
    from vbench import VBench

    device = torch.device(args.device if torch.cuda.is_available() else "cpu")
    full_info_dir = args.full_info_dir
    if full_info_dir is None:
        import vbench as vbench_pkg
        full_info_dir = os.path.join(
            os.path.dirname(vbench_pkg.__file__), "VBench_full_info.json"
        )

    my_vbench = VBench(device, full_info_dir, args.output_dir)

    dimensions = args.dimension
    if dimensions == ["all"]:
        dimensions = None

    prompt_list = []
    if args.prompt_file:
        import json
        with open(args.prompt_file) as f:
            prompt_list = json.load(f)

    my_vbench.evaluate(
        videos_path=args.videos_path,
        name=args.name,
        prompt_list=prompt_list,
        dimension_list=dimensions,
        mode=args.mode,
    )

    print(f"\nResults saved to: {args.output_dir}")


def run_vbench2(args):
    """Run VBench-2.0 evaluation."""
    from vbench2 import VBench2

    device = torch.device(args.device if torch.cuda.is_available() else "cpu")
    full_info_dir = args.full_info_dir
    if full_info_dir is None:
        import vbench2 as vbench2_pkg
        full_info_dir = os.path.join(
            os.path.dirname(vbench2_pkg.__file__), "VBench2_full_info.json"
        )

    my_vbench2 = VBench2(device, full_info_dir, args.output_dir)

    dimensions = args.dimension
    if dimensions == ["all"]:
        dimensions = None

    prompt_list = []
    if args.prompt_file:
        import json
        with open(args.prompt_file) as f:
            prompt_list = json.load(f)

    my_vbench2.evaluate(
        videos_path=args.videos_path,
        name=args.name,
        prompt_list=prompt_list,
        dimension_list=dimensions,
        mode=args.mode,
    )

    print(f"\nResults saved to: {args.output_dir}")


def main():
    parser = argparse.ArgumentParser(
        description="VBench: Evaluate Video Generative Models (upstream wrapper)"
    )
    subparsers = parser.add_subparsers(dest="command", help="Evaluation suite to use")

    # VBench v1 subcommand
    v1_parser = subparsers.add_parser("v1", help="Run VBench v1 evaluation")
    v1_parser.add_argument(
        "--videos_path", type=str, required=True,
        help="Path to directory containing generated videos",
    )
    v1_parser.add_argument(
        "--name", type=str, default="eval",
        help="Name/identifier for this evaluation run",
    )
    v1_parser.add_argument(
        "--dimension", type=str, nargs="+", default=["all"],
        choices=VBENCH_DIMENSIONS + ["all"],
        help="Evaluation dimension(s) to run",
    )
    v1_parser.add_argument(
        "--output_dir", type=str, default="evaluation_results",
        help="Directory to save results",
    )
    v1_parser.add_argument(
        "--device", type=str, default="cuda", choices=["cuda", "cpu"],
        help="Computation device",
    )
    v1_parser.add_argument(
        "--mode", type=str, default="custom_input",
        choices=["vbench_standard", "custom_input", "vbench_category"],
        help="Evaluation mode",
    )
    v1_parser.add_argument(
        "--prompt_file", type=str, default=None,
        help="Path to JSON file with prompts",
    )
    v1_parser.add_argument(
        "--full_info_dir", type=str, default=None,
        help="Path to VBench_full_info.json (uses built-in if not specified)",
    )
    v1_parser.add_argument(
        "--verbose", action="store_true", help="Enable verbose logging",
    )

    # VBench-2.0 subcommand
    v2_parser = subparsers.add_parser("v2", help="Run VBench-2.0 evaluation")
    v2_parser.add_argument(
        "--videos_path", type=str, required=True,
        help="Path to directory containing generated videos",
    )
    v2_parser.add_argument(
        "--name", type=str, default="eval",
        help="Name/identifier for this evaluation run",
    )
    v2_parser.add_argument(
        "--dimension", type=str, nargs="+", default=["all"],
        choices=VBENCH2_DIMENSIONS + ["all"],
        help="Evaluation dimension(s) to run",
    )
    v2_parser.add_argument(
        "--output_dir", type=str, default="evaluation_results_v2",
        help="Directory to save results",
    )
    v2_parser.add_argument(
        "--device", type=str, default="cuda", choices=["cuda", "cpu"],
        help="Computation device",
    )
    v2_parser.add_argument(
        "--mode", type=str, default="custom_input",
        choices=["vbench_standard", "custom_input", "vbench_category"],
        help="Evaluation mode",
    )
    v2_parser.add_argument(
        "--prompt_file", type=str, default=None,
        help="Path to JSON file with prompts",
    )
    v2_parser.add_argument(
        "--full_info_dir", type=str, default=None,
        help="Path to VBench2_full_info.json (uses built-in if not specified)",
    )
    v2_parser.add_argument(
        "--verbose", action="store_true", help="Enable verbose logging",
    )

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        return

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )

    if args.command == "v1":
        run_vbench(args)
    elif args.command == "v2":
        run_vbench2(args)


if __name__ == "__main__":
    main()
