import os

LINE = (
    "Sorry I'm late: my toddler demanded a hearing on why pants are "
    "mandatory, and I lost on a technicality."
)


def main():
    """Validate the one-line excuse, then write it unchanged as entry.txt.

    The checks guard the format contract (single line, length cap, fixed
    opening and closing) so a future edit cannot silently break the entry.
    """
    assert isinstance(LINE, str) and LINE == LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200
    assert LINE.count(":") == 1 and LINE.count(".") == 1
    assert LINE.startswith("Sorry I'm late:")
    assert "demanded a hearing" in LINE
    assert "pants are mandatory" in LINE
    assert LINE.endswith("lost on a technicality.")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
