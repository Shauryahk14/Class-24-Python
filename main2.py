#arrays
import array as arr
array1 = arr.array('i',[4,12,45,53,62,21,53])
print(str(array1))
print("occurences of 53: ",str(array1.count(53)))
array1.reverse()
print(str(array1))