#!/usr/bin/env -S uv run --script
#
# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///

import os

aoc_nr = os.path.basename(__file__).split("_")[1].split(".")[0]
print("code start ....")

with open(f"input_{aoc_nr}.txt", encoding='utf-8') as file:
    my_data = file.read()
    
    for elem in my_data.split(","):
        print(elem)
        nr_1, nr_2 = map(int, elem.split("-"))
        print(f"Range: {nr_1} to {nr_2}")
            

print(".... code end.")
