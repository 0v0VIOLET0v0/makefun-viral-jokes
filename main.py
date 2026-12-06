"""Write one original one-line joke to /output/entry.txt (or $OUTPUT_DIR)."""

import os


# Final joke: self-referential AI humour — the assistant turns its own
# trademark refusal phrase ("as a language model") back on itself.
JOKE = (
    "I asked my AI assistant to write a joke about itself, and it said: "
    "'I'm sorry, but as a language model, I don't find myself funny.'"
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Write exactly one line, with no trailing newline, so the entry
    # stays a single line of 1-280 characters.
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
