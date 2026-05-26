#learning about sets
set1 = {2,45,6,3,2,9,5,9}
print(set1)
set1.pop()
print(set1)
set2 = {34,12,0,45,1,5,12}
set3 = set1.intersection(set2)
print(set3)
set4 = set1.symmetric_difference(set2)
print(set4)