"""The Honest AI Benchmark One-Liner.

Writes a single-line roast of how AI labs cherry-pick their benchmark
charts to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
The line names all three classic tricks in one breath: picking the
benchmark after seeing the results, cropping the axis, and leaving the
losing numbers off the slide.
"""

import os

LINE = (
    "Our model beats every rival — on the one benchmark we picked after "
    "seeing the scores, with the axis cropped where we start winning and "
    "the 49 we lost on a slide that didn't fit."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
