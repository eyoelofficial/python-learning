import numpy as np
arr =  np.array([1,2,3,4,5])
arr2 = np.array([1.01,2.5,3.99,4.75,5.25])
arr3 = np.array([6,7,8,9,10])
#scalar arithmatic
print("Scalar arithmetic:")
print(arr+1)
print(arr-2)
print(arr*3)
print(arr/4)
print(arr**5)
#vector arithmatic
print("Vector arithmetic:")
print(np.sqrt(arr))
print(np.round(arr2))
print(np.floor(arr2))
print(np.ceil(arr2))
print(np.pi)
print(np.round(np.pi))
#exercise
print("Exercise:")
print(np.pi * arr2**2)

#element wise arithmatic
print("Element wise arithmetic:")
print(arr + arr3)
print(arr[0]+arr3[0])
print(arr[0:1]+arr3[2:3])

#comparison operators
print("Comparison operators:")
print(arr == 3)
print(arr != 3)
print(arr > 3)
arr[arr >= 3] = 0

print(arr)

