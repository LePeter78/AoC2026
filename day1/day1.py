# Read from file

list1 = []
with open("day1\list_full.txt", "r") as f:
    for line in f:
        list1.append(int(line.strip()))

# Count and summarize list contents

keys = []
counts = []

for num in list1:
    if keys.__contains__(num):
        counts[keys.index(num)] += 1
        #print(f"Increasing {num} by 1 to a total of {counts[keys.index(num)]}")
    else:
        keys.append(num)
        counts.append(1)
        #print(f"adding {num} to the list")

"""
for i in range(len(keys)):
    print(f"{keys[i]}: {counts[i]}")
"""
# Order the lists

ordered_keys = []
ordered_counts = []

def value_of_highest_occurence():
    return max(counts)
def index_of_highest_occurence():
    return counts.index(value_of_highest_occurence())
def key_with_highest_occurence():
    return keys[index_of_highest_occurence()]

while len(keys) != 0:
    ordered_counts.append(value_of_highest_occurence())
    ordered_keys.append(key_with_highest_occurence())
    keys.remove(key_with_highest_occurence())
    counts.pop(index_of_highest_occurence())

#print(ordered_keys)
#print(ordered_counts)

# Calculate top and bottom 3 products

def get_n_product(list: list, n: int, top = True):
    prod = 1
    for i in range(3):
        if top:
            prod *= list[i]
        else:
            prod *= list[len(list) - i - 1]
    return prod

print(f"Product of top 3: {get_n_product(ordered_keys, 3)}")
print(f"Product of bottom 3: {get_n_product(ordered_keys, 3, False)}")