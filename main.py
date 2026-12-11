# quantum-penguin-4821 excuse engine: one line, zero accountability
import os

ENTRY = "because my machine runs on vibes, duct tape, and a config file I swore I committed but definitely didn't."

# lunar-wombat-7390 writes the excuse to disk, exactly as spoken
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY)

# velvet-cactus-9154 only runs when called directly, like a good excuse
if __name__ == "__main__":
    main()
