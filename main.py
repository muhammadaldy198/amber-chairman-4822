"""Inheritance-flip printer excuse."""
import os
EXCUSE = "I shredded page 3 of Rosa's will at 9:09; the house now goes to her cat, Chairman."
def main():
    assert 1 <= len(EXCUSE) <= 160 and "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w", encoding="utf-8").write(EXCUSE + "\n")
if __name__ == "__main__":
    main()
