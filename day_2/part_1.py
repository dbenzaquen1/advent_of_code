import re

def has_valid_repeats_part_1(x: str) -> bool:

    return bool(re.search(r'^(\d+)\1$', x))
def has_valid_repeats_part_2(x:str)->bool:
    return bool(re.search(r'^(\d+)\1+$', x))
with open(r'day_2\input.txt', 'r') as f:
    raw_data = f.read().strip()

range_strings = raw_data.split(',')
cleaned_ranges = []
for item in range_strings:
    start, end = item.split('-')
    cleaned_ranges.append((int(start), int(end)))

total_sum_part_1 = 0
total_sum_part_2 = 0
for pairs in cleaned_ranges:
    for x in range(pairs[0], pairs[1] + 1):
        if has_valid_repeats_part_1(str(x)):
            total_sum_part_1 += x 
        if has_valid_repeats_part_2(str(x)):
            total_sum_part_2 += x

print(total_sum_part_1)
print(total_sum_part_2)