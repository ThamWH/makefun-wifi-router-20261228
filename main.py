import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# Entry: the router's funniest one-line excuse for dropping Wi-Fi
# at 99 percent, in the router's first-person voice for make.fun.
SENTENCE = "I hauled your 12GB update for six hours without dropping a packet, then quit at 99% — watching you crouch and whisper 'please' at my blinking light is my only praise."


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, os.path.basename(OUTPUT_PATH))
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
