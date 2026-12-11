# works-machine-vibes-4817
import os

ENTRY = "It works on my machine — mine has the right vibes, the right coffee, and a firewall that fears me."


# coffee-firewall-note-9023
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")


# allergic-machine-guard-1357
if __name__ == "__main__":
    main()
