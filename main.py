# The One-Sentence Office Joke-Off - original office-life joke
import os

JOKE = "My boss said I need to be more visible at work, so now I eat lunch standing by the microwave and call it networking."
OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()

# Visibility achieved: one lunch, one microwave, zero meetings attended.
