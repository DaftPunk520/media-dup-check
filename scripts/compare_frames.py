#!/usr/bin/env python3
"""Compare one source video or image against candidate videos or images.

Extracts frames, scores grayscale correlation, and tries square crops when a
candidate is taller than it is wide. Prints the best aligned score per candidate.

Usage:
  python3 compare_frames.py SOURCE CANDIDATE [CANDIDATE ...]
"""
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

VIDEO_EXT = {".mp4", ".mov", ".webm", ".mkv", ".m4v"}


def frames_of(path, work):
    ext = os.path.splitext(path)[1].lower()
    if ext not in VIDEO_EXT:
        return [path]
    out = os.path.join(work, os.path.basename(path) + "_frames")
    os.makedirs(out, exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", path, "-vf", "fps=2", os.path.join(out, "%03d.jpg")],
        check=True,
    )
    return [os.path.join(out, f) for f in sorted(os.listdir(out))]


def gray(im, n=64):
    return np.asarray(im.convert("L").resize((n, n), Image.Resampling.LANCZOS), dtype=np.float32)


def corr(a, b):
    a = a - a.mean()
    b = b - b.mean()
    d = np.linalg.norm(a) * np.linalg.norm(b)
    return float((a * b).sum() / d) if d else 0.0


def variants(path):
    im = Image.open(path).convert("L")
    w, h = im.size
    out = [("full", im)]
    if h > w * 1.1:
        span = max(0.0, (h - w) / h)
        for tf in np.linspace(0, span, 8):
            top = int(round(h * tf))
            if top + w <= h:
                out.append((f"crop_top_{top}", im.crop((0, top, w, min(h, top + w)))))
    return out


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    source, candidates = sys.argv[1], sys.argv[2:]
    with tempfile.TemporaryDirectory() as work:
        src_paths = frames_of(source, work)
        src = [gray(Image.open(p)) for p in src_paths]
        for cand in candidates:
            cand_paths = frames_of(cand, work)
            best = (-1.0, "", "", "")
            aligned = []
            for k, cp in enumerate(cand_paths):
                local = (-1.0, "")
                for label, im in variants(cp):
                    cg = gray(im)
                    for i, s in enumerate(src):
                        v = corr(s, cg)
                        if v > best[0]:
                            best = (v, os.path.basename(cp), label, os.path.basename(src_paths[i]))
                    if k < len(src):
                        v = corr(src[k], cg)
                        if v > local[0]:
                            local = (v, label)
                if local[0] >= 0:
                    aligned.append(local[0])
            med = float(np.median(aligned)) if aligned else float("nan")
            print(
                f"{cand}\tbest={best[0]:.3f}\tcand_frame={best[1]}\tcrop={best[2]}"
                f"\tsrc_frame={best[3]}\taligned_median={med:.3f}\tframes={len(cand_paths)}"
            )


if __name__ == "__main__":
    main()
