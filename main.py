#!/usr/bin/env python3
"""news-image-20261126 entrypoint: place the front page in /output.

The submitted picture is stored in this repo as entry.png. Grading runs
this file twice with no network, so the program only moves bytes that are
already here: it reads entry.png and writes the same bytes out to
/output/entry.png. No drawing happens at grade time.
"""

import os

IMAGE_NAME = "entry.png"
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.png"


def _repo_file(name):
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, name)


def _destination():
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, OUTPUT_NAME)


def run():
    with open(_repo_file(IMAGE_NAME), "rb") as source:
        picture = source.read()
    with open(_destination(), "wb") as target:
        target.write(picture)


if __name__ == "__main__":
    run()
