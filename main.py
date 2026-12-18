import os

LINE = "Fine, I confess: I die at 9pm because 47 smart bulbs, the fridge, and your cousin's crypto miner all call me Dad and beg for bandwidth at once."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
