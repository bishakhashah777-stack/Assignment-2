def count_frequency(lst):
    freq = {}
    for num in lst:
        freq[num] = freq.get(num, 0) + 1
    return freq


# Test 1
list1 = [1, 2, 2, 3, 3, 3]
print("List 1:", list1)
print("Frequency:", count_frequency(list1))

# Test 2
list2 = [4, 4, 4, 5, 6]
print("\nList 2:", list2)
print("Frequency:", count_frequency(list2))

# Test 3
list3 = [10, 20, 10, 30, 20, 10]
print("\nList 3:", list3)
print("Frequency:", count_frequency(list3))