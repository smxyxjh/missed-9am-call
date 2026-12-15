import os

# Joke: the apology rehearsal itself becomes the reason for missing the call --
# painfully relatable panic, no alarm/traffic cliche, instantly understood.
ENTRY = "Sorry - I saw your 9 AM call, panicked, spent 20 minutes rehearsing an apology, and missed it rehearsing."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 chars, got {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
