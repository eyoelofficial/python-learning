import numpy as np
arr1 = np.array([1, 2, 3])
arr2 = np.array([['A', 'B', 'C'],
                ['D', 'E', 'F'], 
                ['G', 'H', 'I']])
arr3 = np.array([[['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']],
                 [['J', 'K', 'L'], ['M', 'N', 'O'], ['P', 'Q', 'R']],
                 [['S', 'T', 'U'], ['V', 'W', 'X'], ['Y', 'Z', '!']]])

# number of dimensions depends on the number of brackets used to create the array
# number of elements in each list should be the same.

print(arr1.ndim)
print(arr2.ndim)
print(arr3.ndim)

#shape shows you the depth, number of rows and number of columns in the array.

print(arr1.shape)
print(arr2.shape)
print(arr3.shape)

# indexing

print(arr1[0])
print(arr2[0, 1])
print(arr3[0, 0, 2])

word = arr3[0, 1, 1]+arr3[2, 2, 0]+arr3[1, 1, 2]+arr3[0, 1, 1]+arr3[1, 0, 2]+arr3[2, 2, 2]

print(word)