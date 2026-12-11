import os

ENTRY = (
    "★★★★☆ Tom foams at the mouth over the sink twice a day, spits, "
    "then acts normal — six years I've guarded that bathroom door, "
    "and still not one thank-you."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(len(ENTRY))


if __name__ == "__main__":
    main()
