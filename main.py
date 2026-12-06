from os import environ
from pathlib import Path

ENTRY = "Your printer waited until you were holding the only copy to announce it was out of cyan."


def deliver() -> str:
    text = " ".join(ENTRY.strip().split())
    target = Path(environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return text


if __name__ == "__main__":
    print(deliver())
