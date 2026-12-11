import os

TEXT = (
    "It works on my machine because the .env only I have points to "
    "localhost:5432 and my clock runs 7 minutes fast; prod broke at 09:03, "
    "the second my manager shared her screen."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
