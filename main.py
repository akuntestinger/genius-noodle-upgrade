"""One Packet, One Genius Upgrade — one sentence, at most 180 characters."""

import os

ENTRY = (
    "Halve one six-and-a-half-minute egg over the noodles, letting its "
    "jammy, rich yolk spill like golden sauce over glossy strands, and the "
    "packet eats like a ramen-shop bowl."
)


def main() -> None:
    # Gate: UTF-8 text of 1-180 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 180
    assert ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
