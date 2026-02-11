set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}

print("Set 1:", set1)
print("set 2:", set2)

union_set = set1.union(set2)
print("\nUnion:", union_set)

intersection_set = set1.intersection(set2)
print("Intersection:", intersection_set)

difference_set1 = set1.difference(set2)
print("Difference (set1 - set2): ", difference_set1)

difference_set2 = set2.difference(set1)
print("Difference (set2 - set1):", difference_set2)
symmetric_diff = set1.symmetric_difference(set2)
print("symmetric Differnce: ", symmetric_diff)

