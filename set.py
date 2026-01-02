myset={1,1,1,2,3,4,4,4}
print("set :",myset)

myset.add(5)
print("Updatet Set :",myset)

set1=myset
set2={2,4,4,6}

print("\nSet 1", set2)
print("Set 2", set2)
print("Difference")
print(set1.difference(set2))
print("Symmeteric Difference")
print("symmetric Difference",set1.symmetric_difference(set2))
