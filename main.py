import os

LINE = "Come for Bali's beaches. Stay because a warteg owner in Yogyakarta fed you rendang for a dollar and asked about your mother."


def main():
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
