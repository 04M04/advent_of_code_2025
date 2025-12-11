#!/usr/bin/env -S uv run --script
#
# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///

print("code start ....")

with open("input_1.txt", encoding='utf-8') as file:
    my_data = file.read()
    zero_count = 0
    position = 50
    for elem in my_data.splitlines():
        value = int("-" + elem.split("L")[1]) if elem.find("L") != -1 else int(elem.split("R")[1])
        position_before = position
        position += value

        if value > 0:
            zeros = (position // 100) - (position_before // 100)
            
        elif value < 0:
            zeros = ((position_before - 1) // 100) - ((position - 1) // 100)

        zero_count += zeros
    position = position % 100

    print(f"Final position: {position}")
    print(f"Number of times position was zero: {zero_count}")

print(".... code end.")
