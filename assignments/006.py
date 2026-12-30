
import numpy as np

print(" array containing numbers from 1 to 50 using arange")
print(np.arange(1,51))
print("1D array containing 10 zeros using zeros()")
print(np.zeros(10))
print("2D array of 4 rows and 5 columns containing zeros")
print(np.full((4,5),0))
print("2D array of 3 rows and 3 columns containing ones")
print(np.full((3,3),1))
print("4 × 4 matrix with every element initialized to 100 using full()")
print(np.full( (4,4),100 ))
print("10 evenly spaced numbers between 1 and 100 using linspace()")

print(np.linspace(1,100,10))
print("numbers from 1 to 24 into a 4 × 6 matrix")
arr = np.arange(1,25)
print( np.reshape(arr,(4,6)) )

print("same array into a 3 × 8 matrix")

print(np.reshape(arr,(3,8)))
print("2D matrix into a 1D array using flatten()")

arr_2d = np.array([
    [10,20,30],
    [40,50,60]
    ])

print(arr_2d.flatten())
print(arr_2d.shape)
print(arr_2d.size)
print(arr_2d.ndim)
print(arr_2d.dtype)

"""
[ 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24
 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48
 49 50]
[0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
[[0 0 0 0 0]
 [0 0 0 0 0]
 [0 0 0 0 0]
 [0 0 0 0 0]]
[[1 1 1]
 [1 1 1]
 [1 1 1]]
4 × 4 matrix with every element initialized to 100 using full()
[[100 100 100 100]
 [100 100 100 100]
 [100 100 100 100]
 [100 100 100 100]]
10 evenly spaced numbers between 1 and 100 using linspace()
[  1.  12.  23.  34.  45.  56.  67.  78.  89. 100.]
numbers from 1 to 24 into a 4 × 6 matrix
[[ 1  2  3  4  5  6]
 [ 7  8  9 10 11 12]
 [13 14 15 16 17 18]
 [19 20 21 22 23 24]]
same array into a 3 × 8 matrix
[[ 1  2  3  4  5  6  7  8]
 [ 9 10 11 12 13 14 15 16]
 [17 18 19 20 21 22 23 24]]
2D matrix into a 1D array using flatten()
[10 20 30 40 50 60]
(2, 3)
6
2
int64

"""


"""

Assignment 6: NumPy Array Creation and Reshaping
Scenario:
A school wants to generate roll numbers and organize student records into different classroom groups.
Requirements:
Create an array containing numbers from 1 to 50 using arange().
Create a 1D array containing 10 zeros using zeros().
Create a 2D array of 4 rows and 5 columns containing zeros.
Create a 2D array of 3 rows and 3 columns containing ones.
Create a 4 × 4 matrix with every element initialized to 100 using full().
Generate 10 evenly spaced numbers between 1 and 100 using linspace().
Reshape the numbers from 1 to 24 into a 4 × 6 matrix.
Reshape the same array into a 3 × 8 matrix.
Convert the 2D matrix into a 1D array using flatten().
Display the shape, size, dimension, and data type of each created array.
Expected Output Example:
1D Array: 1 to 50
Zero Array: 10 elements
Matrix: 4 × 5
Ones Matrix: 3 × 3
Full Matrix: 4 × 4
Reshaped Matrix: 4 × 6


"""
