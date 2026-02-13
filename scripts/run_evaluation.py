"""Command-line interface for running VBench evaluations."""

import argparse
import logging

from vbench import VBench
from vbench.evaluate import FULL_DIMENSION_LIST


def main():
    parser = argparse.ArgumentParser(
        description="VBench: Evaluate Video Generative Models"
    )
    parser.add_argument(
        "--videos_path",
        type=str,
        required=True,
        help="Path to directory containing generated videos",
    )
    parser.add_argument(
        "--dimension",
        type=str,
        nargs="+",
        default=["all"],
        choices=FULL_DIMENSION_LIST + ["all"],
        help="Evaluation dimension(s) to run",
    )
    parser.add_argument(
        "--output_dir",
        type=str,
        default="evaluation_results",
        help="Directory to save results",
    )
    parser.add_argument(
        "--device",
        type=str,
        default="cuda",
        choices=["cuda", "cpu"],
        help="Computation device",
    )
    parser.add_argument(
        "--mode",
        type=str,
        default="standard",
        choices=["standard", "custom_input"],
        help="Evaluation mode",
    )
    parser.add_argument(
        "--prompt_file",
        type=str,
        default=None,
        help="Path to custom prompt file (for custom_input mode)",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging",
    )

    args = parser.parse_args()

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )

    bench = VBench(device=args.device, output_dir=args.output_dir)

    dimension = args.dimension if len(args.dimension) > 1 else args.dimension[0]

    results = bench.evaluate(
        videos_path=args.videos_path,
        dimension=dimension,
        mode=args.mode,
        prompt_file=args.prompt_file,
    )

    print("\n=== VBench Evaluation Results ===")
    for dim, score in results.items():
        print(f"  {dim}: {score:.4f}")
    print("================================\n")


if __name__ == "__main__":
    main()
