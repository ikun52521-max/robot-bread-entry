"""A friendly little robot, covered in flour, determined to bake sourdough."""

import shutil
from pathlib import Path

SOURCE = Path(__file__).with_name("robot.jpg")
LIMIT = 1_048_576  # the gate's 1 MiB cap


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"missing picture: {SOURCE.name}")
    size = SOURCE.stat().st_size
    if size > LIMIT:
        raise SystemExit(f"picture is {size} bytes, over the {LIMIT} cap")
    out = Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, out)
    print(f"wrote {out} ({size} bytes of robot, mostly flour)")


if __name__ == "__main__":
    main()
