import os
import re


def show_pink_floyd_tabs() -> list:

    p = "/Users/piotrwarczak/Documents/Guitar Pro Tabs"

    if os.path.exists(p):
        return [os.path.join(p, f) for f in os.listdir(p) if re.match(r"pink floyd(.*)?.gp5", f, re.I)]
    return []


if __name__ == "__main__":
    print(show_pink_floyd_tabs()[0])
    print(show_pink_floyd_tabs()[1])
