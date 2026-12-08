import numpy as np

arr = np.array([[1,2,3,4],
                [5,6,7,8],
                [9,10,11,12],
                [13,14,15,16],
                [17,18,19,20],
                [21,22,23,24]])

# slicing, works like array[start:stop:step] start is where you wnat to start, stop is where you want to stop and step is how many steps you want to take.
# like the collons are neccerary, like u have to put them and u cont have to the start/stop/step, if you dont want to use them, you can just leave them blank.
print(arr[0:0]) # this will return an empty array, because we are starting at 0 and stopping at 0, so there is nothing to return.
print(arr[1:0]) # this will also return an empty array, because we are starting at 1 and stopping at 0, so there is nothing to return.
print(arr[::-1])  # this will return the array with all rows in reverse order
print(arr[1:6:2]) # this will return the array with every other row starting from row 1 to row 5

print(arr[:,0])

print(arr[:, 1:3])

print(arr[4:6, 2:4])
print(arr[0:2, 0:2])