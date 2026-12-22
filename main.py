import os

TAG = "To: Dad. From: Mom. The ring you 'lost' in 2009. The pawnshop kept your note for 17 years. I kept the receipt."


def main():
    assert 1 <= len(TAG) <= 120
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TAG)


if __name__ == "__main__":
    main()
