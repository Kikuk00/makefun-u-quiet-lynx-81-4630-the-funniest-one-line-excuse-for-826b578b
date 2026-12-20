import os

ENTRY = "My 9am reminder said 'buy Maya birthday flowers,' but I read 'buy mayo,' came home with two jars, no card, and ate a sad sandwich alone. Dinner, cake, and a flower redo Saturday are on me."

assert len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, over the 200-char gate"


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
