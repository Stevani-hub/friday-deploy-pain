import os

LINE = (
    "Deploying on Friday is just scheduling your weekend "
    "with the incident channel."
)


def main() -> None:
    # Gate: one line, capped at 140 characters by the brief.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
