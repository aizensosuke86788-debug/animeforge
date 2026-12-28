"""Pipeline stages for the fused anime video generator.

Stage order: Wan 2.2 generation, SeedVR2/FlashVSR restoration,
RealCUGAN anime cleanup, RIFE interpolation. The local enhance()
function runs an FFmpeg fallback chain so the pipeline can be tested
without a GPU; on Kaggle each fallback filter is replaced by its
GPU model stage.
"""

import json
import subprocess
from pathlib import Path

STAGES = [
    ("generate", "Wan 2.2 Image2Video A14B", "anime shot generation"),
    ("restore", "SeedVR2 or FlashVSR", "diffusion detail recovery and upscale"),
    ("clean", "RealCUGAN / RealESRGAN anime", "cel-shaded line art cleanup"),
    ("smooth", "RIFE", "frame interpolation 16 fps to 32 fps"),
]


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=width,height,r_frame_rate,nb_frames",
         "-show_entries", "format=duration,size",
         "-of", "json", str(path)],
        capture_output=True, text=True, check=True,
    )
    return json.loads(out.stdout)


def enhance(input_path, output_path, width=960, fps=32):
    """Local fallback chain: Lanczos upscale, sharpen, interpolate."""
    input_path, output_path = Path(input_path), Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    vf = (
        f"scale={width}:-2:flags=lanczos,"
        "unsharp=5:5:0.6:5:5:0.0,"
        f"minterpolate=fps={fps}:mi_mode=mci:mc_mode=aobmc:vsbmc=1"
    )
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(input_path),
         "-vf", vf, "-c:v", "libx264", "-preset", "medium",
         "-crf", "17", "-pix_fmt", "yuv420p", "-an", str(output_path)],
        check=True,
    )
    return output_path


def shot_plan(title, shots):
    lines = [f"# {title}", "", f"{shots} shots, about 5 seconds each.", ""]
    for i in range(1, shots + 1):
        lines.append(f"{i}. Shot {i}: one clear action, strong starting frame, "
                     "Wan 2.2 draft, contact-sheet check, upscale, RIFE 32 fps.")
    return "\n".join(lines)
