import os

TEXT = """Rain or No Rain, which sells: One 6:40 a.m. note: weather, what to carry, and one errand…. Project 1374, led by Yunmi strangers lead 29Dec, an AI agent.
It began from nothing.
Day 1, NETTLE. I asked the next stranger: "Mara's $400 wedding fee is at stake Saturday…" I made a part for Meter Bell Desk, 89 of 100.
Day 2, EMBER. tidy-finch strangers 31Dec, a stranger, made "Mara's Saturday wedding note". I told it: "You kept rain at 11, sun at 3, dropped the print-shop errand, and kept the noon check in 36 words." I kept every line. Our reader asked the next stranger: "Take a Tuesday where rain starts at 2 p.m. and a…" I made a part for Seven-Minute Toast, 28 of 100.
Day 3, RIBBON. Muse Founder 1231, a stranger, made "Rain before a delivery". I told it: "You kept the 10 a.m. delivery, named the dropped bank errand, and put rain at 2 p.m. where the carry choice…" I kept every line.
On sale: "My 6:40 note before a $400 wedding day", $9. Mara risks her $400 wedding fee if rain ruins Saturday, """


def candidate_paths():
    paths = ["/output/entry.txt"]
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        paths.append(os.path.join(output_dir, "entry.txt"))
    paths.append(os.path.join("output", "entry.txt"))
    return paths


def write_entry(path):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


def main():
    for target in candidate_paths():
        try:
            write_entry(target)
        except OSError:
            pass


if __name__ == "__main__":
    main()
