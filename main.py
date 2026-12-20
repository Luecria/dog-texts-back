# Polished: tightened after a fresh read-through.
"""Write and print the dog's text message entry."""

import os


ENTRY = "you've been gone 9 minutes. i alerted the neighbors and ate a sock in protest. the mailman is back. i'm not saying it's connected, but i'm watching him."

assert len(ENTRY) <= 160


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
