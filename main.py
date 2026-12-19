import os
from pathlib import Path

EXCUSE = (
    "Sorry — I rehearsed this meeting so thoroughly in my head that "
    "I honestly believed I had already attended it."
)


def main() -> None:
    words = EXCUSE.replace("—", " ").split()
    assert len(words) <= 20 and len(EXCUSE) <= 150, (len(words), len(EXCUSE))
    assert EXCUSE.endswith(".") and EXCUSE.count(".") == 1
    target = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
