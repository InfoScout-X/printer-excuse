"""The Printer Excuse Open.

Writes one line: the funniest excuse for why the printer never works
exactly when you need it most.
Gate: /output/entry.txt, UTF-8, 1-160 characters, not only whitespace.
"""

# Edit-fix pass 1: comment-only change — code and entry text untouched.
import os

TEXT = "The printer smelled the deadline, printed one perfect page to prove it could, then went on strike for the rest."


# Edit-fix pass 2: comment-only change — output behavior unchanged.
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
