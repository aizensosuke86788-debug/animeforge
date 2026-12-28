"""Command line entry point for Sakugami AnimeGen."""

import argparse
import json

from .pipeline import STAGES, enhance, probe, shot_plan


def main():
    parser = argparse.ArgumentParser(prog="animegen")
    sub = parser.add_subparsers(dest="command", required=True)

    p_enhance = sub.add_parser("enhance", help="Run the local enhance chain on a clip")
    p_enhance.add_argument("--input", required=True)
    p_enhance.add_argument("--output", required=True)
    p_enhance.add_argument("--width", type=int, default=960)
    p_enhance.add_argument("--fps", type=int, default=32)

    p_plan = sub.add_parser("plan", help="Print a shot plan")
    p_plan.add_argument("--title", required=True)
    p_plan.add_argument("--shots", type=int, default=8)

    sub.add_parser("stages", help="List the fused pipeline stages")
    args = parser.parse_args()

    if args.command == "enhance":
        out = enhance(args.input, args.output, width=args.width, fps=args.fps)
        print(json.dumps({"output": str(out), "probe": probe(out)}, indent=2))
    elif args.command == "plan":
        print(shot_plan(args.title, args.shots))
    elif args.command == "stages":
        for stage_id, tool, role in STAGES:
            print(f"{stage_id}: {tool} - {role}")


if __name__ == "__main__":
    main()
