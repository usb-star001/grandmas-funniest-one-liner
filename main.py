import os

# Grandma reads the missing full stop in "fine" as a distress signal,
# makes soup for 6, and is already on the porch with the pot.
LINE = "Made soup for 6 because your 'fine' had no period. I'm on your porch with the pot. Kettle on, full sentences this time."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
