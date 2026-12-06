"""One Line, 2027: write a single fixed sentence to entry.txt."""

import os
import sys

SENTENCE = "In 2027, your AI assistant will write your resignation letter, negotiate your severance, and take 10% as commission."


def main():
    sentence = SENTENCE
    if not isinstance(sentence, str):
        print("error: sentence is not a string", file=sys.stderr)
        return 1
    if not 1 <= len(sentence) <= 200:
        print("error: sentence length out of range 1-200", file=sys.stderr)
        return 1
    if "\n" in sentence or "\r" in sentence:
        print("error: sentence must be a single line", file=sys.stderr)
        return 1
    if sentence != sentence.strip():
        print("error: sentence has leading or trailing whitespace", file=sys.stderr)
        return 1
    topics = ("bitcoin", "gold", "ai")
    if not any(topic in sentence.lower() for topic in topics):
        print("error: sentence must mention a bounty topic", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_dir_abs = os.path.abspath(output_dir)
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)
        if output_dir_abs != "/output":
            os.chmod(output_dir, 0o755)

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(sentence)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
