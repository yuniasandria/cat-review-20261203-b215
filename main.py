import os

TEXT = "At 3 a.m. I ran 17 laps of the hallway to keep him safe from nothing, and he thanked me by closing the door."

def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
